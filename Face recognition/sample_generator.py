"""
Run this script ONCE to capture face images for training.
It will open your webcam and collect 50 sample images.
"""

import cv2
import os

cascade_path = os.path.join(os.path.dirname(__file__), "haarcascade_frontalface_default.xml")
face_cascade = cv2.CascadeClassifier(cascade_path)

cam = cv2.VideoCapture(0)
cam.set(3, 640)
cam.set(4, 480)

user_id = 1
count = 0
samples_dir = os.path.join(os.path.dirname(__file__), "samples")
os.makedirs(samples_dir, exist_ok=True)

print("[Sample Generator] Starting – press ESC to quit early.")
print("[Sample Generator] Collecting 50 face samples...")

while True:
    ret, img = cam.read()
    if not ret:
        break
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:
        count += 1
        filename = os.path.join(samples_dir, f"User.{user_id}.{count}.jpg")
        cv2.imwrite(filename, gray[y:y + h, x:x + w])
        cv2.rectangle(img, (x, y), (x + w, y + h), (255, 0, 0), 2)
        cv2.putText(img, f"Samples: {count}/50", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)

    cv2.imshow("Sample Generator – look at the camera", img)
    if cv2.waitKey(100) == 27 or count >= 50:
        break

cam.release()
cv2.destroyAllWindows()
print(f"[Sample Generator] Done! {count} samples saved to '{samples_dir}'")
print("[Sample Generator] Now run 'model_trainer.py' to train the model.")
