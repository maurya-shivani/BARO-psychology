import cv2
import numpy as np
from backend.command import speak

# Load Haar Cascade
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

def emotion_detection():
    cam = cv2.VideoCapture(0, cv2.CAP_DSHOW)

    if not cam.isOpened():
        speak("Camera not available")
        return "neutral"

    cam.set(cv2.CAP_PROP_FRAME_WIDTH, 320)
    cam.set(cv2.CAP_PROP_FRAME_HEIGHT, 240)

    # speak("Analyzing your facial expression")

    ret, frame = cam.read()
    cam.release()
    cv2.destroyAllWindows()

    if not ret:
        speak("Unable to capture image")
        return "neutral"

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    if len(faces) == 0:
        speak("I couldn't see your face clearly")
        return "neutral"

    (x, y, w, h) = faces[0]  # Use first detected face
    roi_gray = gray[y:y+h, x:x+w]

    brightness = np.mean(roi_gray)
    contrast = np.std(roi_gray)

    # Tuned thresholds
    if contrast > 55:
        emotion = "happy"
    elif brightness < 95:
        emotion = "sad"
    else:
        emotion = "neutral"

    responses = {
        "happy": "You look happy.",
        "sad": "You seem a little sad.",
        "neutral": "You look calm."
    }

    speak(responses[emotion])
    return emotion
