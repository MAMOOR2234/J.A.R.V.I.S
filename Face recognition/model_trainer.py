"""
Run this script AFTER sample_generator.py.
It trains the LBPH face recognizer and saves the model.
"""

import cv2
import os
import numpy as np
from PIL import Image

samples_dir = os.path.join(os.path.dirname(__file__), "samples")
trainer_dir = os.path.join(os.path.dirname(__file__), "trainer")
os.makedirs(trainer_dir, exist_ok=True)

cascade_path = os.path.join(os.path.dirname(__file__), "haarcascade_frontalface_default.xml")
face_cascade = cv2.CascadeClassifier(cascade_path)
recognizer = cv2.face.LBPHFaceRecognizer_create()


def get_images_and_labels(path):
    image_paths = [os.path.join(path, f) for f in os.listdir(path) if f.endswith(".jpg")]
    face_samples = []
    ids = []
    for img_path in image_paths:
        pil_img = Image.open(img_path).convert("L")
        img_arr = np.array(pil_img, "uint8")
        # Extract user ID from filename: User.{id}.{count}.jpg
        user_id = int(os.path.basename(img_path).split(".")[1])
        faces = face_cascade.detectMultiScale(img_arr)
        for (x, y, w, h) in faces:
            face_samples.append(img_arr[y:y + h, x:x + w])
            ids.append(user_id)
    return face_samples, ids


print("[Trainer] Reading sample images...")
faces, ids = get_images_and_labels(samples_dir)

if not faces:
    print("[Trainer] No face samples found. Run sample_generator.py first.")
else:
    print(f"[Trainer] Training on {len(faces)} samples...")
    recognizer.train(faces, np.array(ids))
    model_path = os.path.join(trainer_dir, "trainer.yml")
    recognizer.write(model_path)
    print(f"[Trainer] Model saved to '{model_path}'")
    print("[Trainer] Face recognition is ready. Run jarvis.py to start JARVIS.")
