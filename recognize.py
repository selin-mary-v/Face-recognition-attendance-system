import cv2
import mysql.connector
from datetime import datetime

# --- MySQL Connection ---
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="", # XAMPP default is empty
    database="attendance_db"
)
cursor = db.cursor()
print("Connected to MySQL!")

# --- Load Recognizer ---
recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.read("trainer.yml")
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

# Change this to your names - must match your train.py
# Example: {1: "Selin", 2: "Mary"}
inv_labels = {0: "Selin"}

marked_today = set() # To avoid duplicate attendance

while True:
    ret, frame = cap.read()
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)
    for (x, y, w, h) in faces:
        face_img = gray[y:y+h, x:x+w]
        id_, conf = recognizer.predict(face_img)
        if conf < 70:
            name = inv_labels[id_]
            text = f"{name} - {round(100-conf)}%"

# --- SAVE ATTENDANCE TO MYSQL (only once per day) ---
            if name not in marked_today:
                now = datetime.now()
                date_today = now.date()
                time_now = now.time()
                cursor.execute(
                    "SELECT * FROM attendance WHERE student_name=%s AND date=%s",
                    (name, date_today)
                )
                if cursor.fetchone() is None:
                    cursor.execute(
                        "INSERT INTO attendance (student_id, student_name, date, time, status) VALUES (%s, %s, %s, %s, %s)",
                        (id_, name, date_today, time_now, "Present")
)
                    db.commit()
                    print(f"Attendance marked: {name} - {date_today} {time_now}")
                marked_today.add(name)
        else:
            name = "Unknown"
            text = "Unknown"

        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
        cv2.putText(frame, text, (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

    cv2.imshow("Face Recognition", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
db.close()
