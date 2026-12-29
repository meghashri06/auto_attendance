# 📷 Auto Attendance: Face Recognition Attendance

A camera in the classroom recognises students' faces and **marks them Present automatically**, with no roll call.

## The problem
Manual roll call uses up class time and allows proxy attendance.

## How it works
1. Keep one photo of each student in a `known_faces` folder, named after the student.
2. Run the program during a class period.
3. The camera scans for **30 seconds** and recognises the faces it sees.
4. Each recognised student is marked **Present** in that day's Excel sheet.
5. A report of **present and absent** students is emailed for that period.

`Camera → Face recognition → Excel sheet → Email report`

## Features
- Knows the current period from the timetable (8 periods)
- Marks each student once per scan
- One Excel file per day with name, period, date and time
- Present and absent list sent by email

## Built with
Python, OpenCV, face_recognition, openpyxl, smtplib

## Run it
```bash
pip install opencv-python face_recognition openpyxl numpy
python auto_attendance.py
```
Before running, set your own sender email, app password and receiver email in the script.

---
Built by [Meghashri Chandrasekaran](https://github.com/meghashri06)
