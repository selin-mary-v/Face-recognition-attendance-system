import cv2
import os

# Ask for ID and Name
face_id = input("Enter ID (e.g. 1): ")
name = input("Enter Name (e.g. Selin): ")

# Create folder
folder = f"dataset/{name}_{face_id}"
os.makedirs(folder, exist_ok=True)

face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

count = 0
TOTAL = 100
print("Look at camera... Press q to stop early")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:
        count += 1
        # Save photo
        cv2.imwrite(f"{folder}/{count}.jpg", gray[y:y+h, x:x+w])

        # --- 100% PROGRESS - IDHU DHAAN PUDHUSU ---
        percent = int((count / TOTAL) * 100)
        if percent > 100:
            percent = 100

        # Green box
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
        # Name + % on face
        cv2.putText(frame, f"{name} - {percent}%", (x, y-10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)

        # Progress Bar mela
        cv2.rectangle(frame, (10, 10), (410, 35), (255, 255, 255), 2)
        bar_width = int((count / TOTAL) * 400)
        if bar_width > 400:
            bar_width = 400
        cv2.rectangle(frame, (10, 10), (10 + bar_width, 35), (0, 255, 0), -1)
        cv2.putText(frame, f"{count}/{TOTAL} - {percent}%", (130, 70),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)

    cv2.imshow("Capturing - Press q to stop", frame)

    # 100 vandha auto stop
    if count >= TOTAL:
        print("100% DONE! Capturing complete!")
        cv2.waitKey(2000)
        break

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
print(f"Saved {count} photos for {name}")