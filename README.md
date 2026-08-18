# ⚡ AI-Based Smart Attendance Monitoring System

A modernized, high-performance web platform that predicts and monitors student attendance using Machine Learning and predictive heuristics.

---

## 🚀 Key Features

- **Executive Analytics Dashboard**: Real-time KPI summary cards, interactive Chart.js donut and bar charts, and recent activity logs.
- **AI Attendance Predictor**: Dynamic prediction form with live student attendance ratio estimation, quick presets, and date inputs.
- **Pedagogical Action Plans**: Generates customized recommendations and risk intervention steps based on classification tiers (High, Medium, Low).
- **Historical Audit Log**: Searchable and filterable prediction database with real-time keyword search and category filters.
- **CSV Data Export**: One-click download of attendance prediction records for offline reporting.
- **Faculty & Student Portals**: Role-based login interfaces with pre-filled demo access.

---

## 📁 Project Structure

```
AI-Based-Smart-Attendance-Monitoring-System/
├── app.py                      # Flask backend application & routing
├── database/
│   ├── db.py                   # SQLite database manager & queries
│   └── attendance.db           # Persistent SQLite database file
├── data/
│   └── attendance_cleaned.csv  # Cleaned attendance dataset
├── ml/
│   ├── model_training.py       # Random Forest classifier training
│   ├── predict.py              # ML inference helper
│   ├── data_cleaning.py        # Data cleaning routines
│   ├── eda.py                  # Exploratory data analysis
│   └── utils.py                # Math & feature engineering utils
├── models/                     # Trained ML model weights (.pkl)
├── static/
│   └── css/
│       └── style.css           # Modern CSS Design System
├── templates/
│   ├── index.html              # Landing page
│   ├── dashboard.html          # Analytics dashboard
│   ├── predict.html            # Prediction input workspace
│   ├── result.html             # Detailed prediction scorecard
│   ├── history.html            # Historical records table
│   ├── teacher_login.html      # Faculty portal login
│   ├── student_login.html      # Student portal login
│   └── login.html              # Role portal selector
├── check_tables.py             # Database inspection script
└── requirements.txt            # Python dependencies
```

---

## 🛠️ Installation & Running Locally

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Application**:
   ```bash
   python app.py
   ```

3. **Open the Web Interface**:
   Open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser.

---

## 🔑 Demo Credentials

- **Faculty Portal**: `teacher@school.edu` / `teacher123`
- **Student Portal**: `student@school.edu` / `student123`
