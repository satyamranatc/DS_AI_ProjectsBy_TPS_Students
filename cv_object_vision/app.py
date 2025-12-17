import cv2
import time
import os
import numpy as np
from flask import Flask, render_template, Response

app = Flask(__name__)

class VideoCamera(object):
    def __init__(self):
        self.video = cv2.VideoCapture(0)
        # Load Face Cascade
        self.face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

    def __del__(self):
        self.video.release()

    def get_frame(self):
        success, image = self.video.read()
        if not success:
            return None
        
        # Design: Beautiful Bounding Box
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        faces = self.face_cascade.detectMultiScale(gray, 1.1, 4)

        for (x, y, w, h) in faces:
            # Draw a modern looking corner box
            color = (0, 242, 255) # Cyan
            thickness = 2
            line_len = 20
            
            # Top Left
            cv2.line(image, (x, y), (x + line_len, y), color, thickness)
            cv2.line(image, (x, y), (x, y + line_len), color, thickness)
            
            # Top Right
            cv2.line(image, (x + w, y), (x + w - line_len, y), color, thickness)
            cv2.line(image, (x + w, y), (x + w, y + line_len), color, thickness)
            
            # Bottom Left
            cv2.line(image, (x, y + h), (x + line_len, y + h), color, thickness)
            cv2.line(image, (x, y + h), (x, y + h - line_len), color, thickness)

            # Bottom Right
            cv2.line(image, (x + w, y + h), (x + w - line_len, y + h), color, thickness)
            cv2.line(image, (x + w, y + h), (x + w, y + h - line_len), color, thickness)

            # Label with background
            label = "Person"
            (fw, fh), _ = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2)
            cv2.rectangle(image, (x, y - 25), (x + fw + 10, y), color, -1)
            cv2.putText(image, label, (x + 5, y - 8), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 2)

        ret, jpeg = cv2.imencode('.jpg', image)
        return jpeg.tobytes()

@app.route('/')
def index():
    return render_template('index.html')

def gen(camera):
    while True:
        frame = camera.get_frame()
        if frame:
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n\r\n')
        else:
            time.sleep(0.1)

@app.route('/video_feed')
def video_feed():
    return Response(gen(VideoCamera()),
                    mimetype='multipart/x-mixed-replace; boundary=frame')

if __name__ == '__main__':
    app.run(debug=True, port=5002)
