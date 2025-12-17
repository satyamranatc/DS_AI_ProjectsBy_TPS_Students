import cv2
import mediapipe as mp
import pyautogui
import math
import numpy as np

# Initialize MediaPipe Hands
mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils
hands = mp_hands.Hands(min_detection_confidence=0.7, min_tracking_confidence=0.7)

# Capture Video
cap = cv2.VideoCapture(0)

def calculate_distance(p1, p2):
    return math.hypot(p2[0] - p1[0], p2[1] - p1[1])

print("Hand Tracking Started. Press 'q' to exit.")
print("Gestures: \n - Pinch (Thumb-Index) to control volume.\n - Open Palm to ensure tracking.")

while cap.isOpened():
    success, image = cap.read()
    if not success:
        continue

    # Convert to RGB for MediaPipe
    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    results = hands.process(image_rgb)

    # Draw landmarks
    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            mp_drawing.draw_landmarks(image, hand_landmarks, mp_hands.HAND_CONNECTIONS)

            # Get coordinates of Index tip (8) and Thumb tip (4)
            h, w, c = image.shape
            index_tip = (int(hand_landmarks.landmark[8].x * w), int(hand_landmarks.landmark[8].y * h))
            thumb_tip = (int(hand_landmarks.landmark[4].x * w), int(hand_landmarks.landmark[4].y * h))
            
            # Draw circle on tips
            cv2.circle(image, index_tip, 10, (255, 0, 0), cv2.FILLED)
            cv2.circle(image, thumb_tip, 10, (255, 0, 0), cv2.FILLED)
            cv2.line(image, index_tip, thumb_tip, (255, 0, 255), 3)
            
            distance = calculate_distance(index_tip, thumb_tip)
            
            # Interpolate distance to volume range (pseudo-code logic)
            # Distance Usually ~30 (closed) to ~200 (open)
            # Map 30-200 to 0-100 volume usually, but here we trigger keys
            
            # Center of the line
            cx, cy = (index_tip[0] + thumb_tip[0]) // 2, (index_tip[1] + thumb_tip[1]) // 2
            
            if distance < 50:
                cv2.circle(image, (cx, cy), 10, (0, 255, 0), cv2.FILLED)
                cv2.putText(image, "Volume UP", (50, 50), cv2.FONT_HERSHEY_PLAIN, 2, (0, 255, 0), 2)
                # pyautogui.press('volumeup') # Uncomment to enable actual control (Safety: commented for dev)
            elif distance > 150:
                 cv2.putText(image, "Volume DOWN", (50, 50), cv2.FONT_HERSHEY_PLAIN, 2, (0, 0, 255), 2)
                 # pyautogui.press('volumedown') # Uncomment to enable actual control

    cv2.imshow('Gesture Media Controller', image)
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
