import cv2
import face_recognition
import os
import numpy as np
from datetime import datetime, date, time as dtime
import openpyxl
import smtplib
from email.message import EmailMessage
import time
KNOWN_PATH = 'known_faces'
UNKNOWN_PATH = 'unknown_faces'
SCAN_DURATION = 30     # seconds
THRESHOLD = 0.40

SENDER_EMAIL = "meghashrichandrasekaran@gmail.com"
SENDER_PASSWORD = "pcfchkir emgqftvi"
RECEIVER_EMAIL = "meghashri106@gmail.com"

#PERIOD TIMINGS

PERIODS = {
    "Period_1": (dtime(9, 0), dtime(10, 0)),
    "Period_2": (dtime(10, 0), dtime(10, 45)),
    "Period_3": (dtime(10, 45), dtime(11, 30)),
    "Period_4": (dtime(11, 45), dtime(12, 30)),
    "Period_5": (dtime(12, 30), dtime(13, 15)),
    "Period_6": (dtime(14, 5), dtime(14, 50)),
    "Period_7": (dtime(14, 50), dtime(15, 35)),
    "Period_8": (dtime(15, 50), dtime(16, 30)),
}


# FIND CURRENT PERIOD

def get_current_period():
    now = datetime.now().time()
    for period, (start, end) in PERIODS.items():
        if start <= now <= end:
            return period
    return None


# LOAD KNOWN FACES

known_encodings = []
known_names = []

if not os.path.exists(KNOWN_PATH):
    os.makedirs(KNOWN_PATH)

for filename in os.listdir(KNOWN_PATH):
    if filename.endswith((".jpg", ".png", ".jpeg")):
        img = face_recognition.load_image_file(f"{KNOWN_PATH}/{filename}")
        enc = face_recognition.face_encodings(img)[0]
        name = os.path.splitext(filename)[0]
        known_encodings.append(enc)
        known_names.append(name)

print(" Known faces loaded:", len(known_names))


# CREATE DAILY SHEET

def get_sheet():
    today = date.today().strftime("%Y-%m-%d")
    filename = f"Attendance_{today}.xlsx"

    if not os.path.exists(filename):
        wb = openpyxl.Workbook()
        ws = wb.active
        ws.title = "Attendance"
        ws.append(["Name", "Period", "Date", "Time"])
        wb.save(filename)
        print(f" Created {filename}")

    return filename

#mark attendance

def mark_attendance(name, period):
    filename = get_sheet()
    wb = openpyxl.load_workbook(filename)
    ws = wb.active
    now = datetime.now()

    ws.append([name, period, now.strftime("%Y-%m-%d"), now.strftime("%H:%M:%S")])
    wb.save(filename)
    print(f"✔ Marked {name} as PRESENT for {period}")


# SEND EMAIL

def send_email(present_list, absent_list, period):
    msg = EmailMessage()
    msg["Subject"] = f"{period} Attendance Report"
    msg["From"] = SENDER_EMAIL
    msg["To"] = RECEIVER_EMAIL

    body = f"""
Attendance Report for {period}

Present Students:
{", ".join(present_list) if present_list else "None"}

Absent Students:
{", ".join(absent_list) if absent_list else "None"}
    """

    msg.set_content(body)

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        server.send_message(msg)
        server.quit()
        print("Email sent successfully!")
    except Exception as e:
        print("Email sending failed:", e)


# FACE SCANNING

def start_scan():
    period = get_current_period()
    if period is None:
        print(" Not inside any period time.")
        return

    print(f"\n Current Period: {period}")
    print(" Scanning Started...")

    cap = cv2.VideoCapture(0)
    detected = set()

    start_time = time.time()

    while True:
        success, frame = cap.read()
        if not success:
            break

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        locations = face_recognition.face_locations(rgb)
        encodings = face_recognition.face_encodings(rgb, locations)

        for enc in encodings:
            matches = face_recognition.compare_faces(known_encodings, enc, tolerance=THRESHOLD)
            face_dist = face_recognition.face_distance(known_encodings, enc)

            if len(face_dist) > 0:
                best_match = np.argmin(face_dist)
                if matches[best_match]:
                    name = known_names[best_match]
                    if name not in detected:
                        detected.add(name)
                        mark_attendance(name, period)

        cv2.imshow("Attendance System", frame)

        if cv2.waitKey(1) == ord('q'):
            break

        if time.time() - start_time > SCAN_DURATION:
            break

    cap.release()
    cv2.destroyAllWindows()

    # PRESENT & ABSENT
    present = list(detected)
    absent = [name for name in known_names if name not in detected]

    print("\n Scan Summary")
    print("Present:", present)
    print("Absent:", absent)

    send_email(present, absent, period)


# START PROGRAM

start_scan()
