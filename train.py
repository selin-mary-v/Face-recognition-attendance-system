import cv2
import os
import numpy as np
import pickle
faces = []
ids = []
labels = {}
current_id = 0
for person in os.listdir("dataset"):
    if person not in labels:
        labels[person] = current_id
        current_id += 1
    person_id = labels[person]
    person_folder = os.path.join("dataset", person)
    for file in os.listdir(person_folder):
        img_path = os.path.join(person_folder, file)
        img = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
        faces.append(img)
        ids.append(person_id)
recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.train(faces, np.array(ids))
recognizer.write("trainer.yml")
with open("labels.pkl", "wb") as f:
    pickle.dump(labels, f)
print("Training Done! Persons:", labels)
