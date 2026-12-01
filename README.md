# Attendance Analysis Web App

A simple Flask web app that analyzes student attendance using statistics concepts used in machine learning.

## Statistics concepts used
- **Descriptive statistics**: mean, median, standard deviation
- **Z-score**: flags students with unusually low attendance
- **Pearson correlation**: relation between attendance and marks
- **Simple linear regression (least squares)**: predicts marks from attendance

## Run locally
```bash
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000

## Use your own data
Upload a CSV with columns: `name, attendance, marks` (see `data/attendance.csv`).

## Project structure
```
app.py              # Flask backend + statistics
templates/index.html# Frontend (Chart.js)
data/attendance.csv # Sample data
requirements.txt
```

