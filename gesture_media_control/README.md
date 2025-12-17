# Gesture Media Controller

Control your computer's media volume using hand gestures powered by MediaPipe and OpenCV.

## Features

- **Real-time Hand Tracking**: Uses Google's MediaPipe for high-fidelity hand landmark detection.
- **Gesture Recognition**: Detects "Pinch" gestures to trigger actions.
- **Volume Control**: Map distance between thumb and index finger to Volume Up/Down.

## How to Run

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the script:
   ```bash
   python main.py
   ```
3. Show your hand to the camera:
   - **Pinch (Three fingers close)**: Volume triggers (configured in script).
   - Press 'q' to quit.

## Note

The `pyautogui` commands are currently commented out for safety during initial testing. Uncomment them in `main.py` to enable actual system control.

---

_Created by: Kapil Verma_
