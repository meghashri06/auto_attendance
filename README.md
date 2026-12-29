# 📋 Automatic Attendance
**Marks attendance by recognising faces through a webcam, then emails the report.**

## How it works
1. Loads student photos from `known_faces/` (file name = student name)
2. Finds the current class period from the timetable
3. Scans the webcam for 30 seconds and matches faces
4. Writes present students to a daily Excel sheet
5. Emails the present and absent lists

## Built with
Python · OpenCV · face_recognition · NumPy · openpyxl · smtplib

## Run it
```bash
pip install opencv-python face_recognition numpy openpyxl
python auto_attendance.py
```
Set your own sender email and app password first. Never commit them to GitHub.

## Privacy
Face images are personal data. Use photos only with consent, and keep them out of the repository.

---
Built by [Meghashri Chandrasekaran](https://github.com/meghashri06)
