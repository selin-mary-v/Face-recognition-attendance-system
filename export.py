import mysql.connector
import csv

# MySQL la irundhu edukkura
conn = mysql.connector.connect(host="localhost", user="root", password="", database="attendance_db")
cursor = conn.cursor()
cursor.execute("SELECT * FROM attendance")
rows = cursor.fetchall()

# Spreadsheet (CSV) la ezhudhura
with open("attendance.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["ID", "Student ID", "Name", "Date", "Time", "Status"])  # Heading
    writer.writerows(rows)

print(f"Done! {len(rows)} rows saved to attendance.csv")
conn.close()