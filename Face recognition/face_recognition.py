"""
Standalone face recognition test script.
Run this to verify the trained model works before starting JARVIS.
"""

import cv2
import os

cascade_path = os.path.join(os.path.dirname(__file__), "haarcascade_frontalface_default.xml")
trainer_path = os.path.join(os.path.dirname(__file__), "trainer", "trainer.yml")

if not os.path.exists(trainer_path):
    print("[Face Recognition] No model found. Run model_trainer.py first.")
    exit(1)

recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.read(trainer_path)
face_cascade = cv2.CascadeClassifier(cascade_path)

cap = cv2.VideoCapture(0)
print("[Face Recognition] Press ESC to exit.")

while True:
    ret, frame = cap.read()
    if not ret:
        break
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:
        id_, confidence = recognizer.predict(gray[y:y + h, x:x + w])
        if confidence < 50:
            label = f"Authorized ({100 - int(confidence)}%)"
            color = (0, 255, 0)
        else:
            label = f"Unknown ({100 - int(confidence)}%)"
            color = (0, 0, 255)
        cv2.rectangle(frame, (x, y), (x + w, y + h), color, 2)
        cv2.putText(frame, label, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)

    cv2.imshow("JARVIS – Face Recognition Test", frame)
    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()
