# Management Buddy — Flask Web Application

## Project
AI-Based Predictive Decision-Making System for Colleges

This version does NOT use Streamlit. It uses:
- Python + Flask backend
- HTML + Jinja templates
- CSS responsive interface
- JavaScript + Chart.js charts
- SQLite database
- Scikit-learn ML models
- AI decision assistant
- ReportLab PDF reports

## Features
- Role-based login: Admin, Principal, Faculty, Student
- College dashboard
- Student academic-risk prediction
- Placement probability prediction
- Admission forecasting
- Resource demand prediction
- AI Management Buddy
- Alerts
- PDF report
- Responsive HTML/CSS UI

## Run on Windows

```bat
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Open:
http://127.0.0.1:5000

## Demo accounts

admin / admin123
principal / principal123
faculty / faculty123
student / student123

The first run automatically creates a synthetic demonstration dataset in SQLite.
