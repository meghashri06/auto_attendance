<div align="center">

![Auto Attendance](readme-assets/banner.svg)

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white) ![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white) ![Excel](https://img.shields.io/badge/Excel-217346?style=for-the-badge)

</div>

A camera in the classroom recognises students' faces and **marks them Present automatically**, with no roll call.

## 📸 Sample output

**What a scan produces**

![What a scan produces](readme-assets/attendance-sample.jpg)

## ❓ The problem
Manual roll call uses up class time and allows proxy attendance.

## ⚙️ How it works
1. Keep one photo of each student in a `known_faces` folder, named after the student.
2. Run the program during a class period.
3. The camera scans for **30 seconds** and recognises the faces it sees.
4. Each recognised student is marked **Present** in that day's Excel sheet.
5. A report of **present and absent** students is emailed for that period.

```mermaid
flowchart LR
A([📷 Camera]) --> B[🧠 Face recognition] --> C[📊 Excel sheet] --> D([📧 Email report])
```

## ⭐ Features
- Knows the current period from the timetable (8 periods)
- Marks each student once per scan
- One Excel file per day with name, period, date and time
- Present and absent list sent by email

## 🧰 Built with
Python, OpenCV, face_recognition, openpyxl, smtplib

## ▶️ Run it
```bash
pip install opencv-python face_recognition openpyxl numpy
python auto_attendance.py
```
Before running, set your own sender email, app password and receiver email in the script.

---
Built by [Meghashri Chandrasekaran](https://github.com/meghashri06)
