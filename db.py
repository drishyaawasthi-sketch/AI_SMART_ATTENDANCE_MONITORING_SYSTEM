import sqlite3
import os

# Deterministic database path resolution
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE_NAME = os.path.join(BASE_DIR, "attendance.db")


def create_connection():
    """Create a database connection to the SQLite database."""
    connection = sqlite3.connect(DATABASE_NAME)
    connection.row_factory = sqlite3.Row
    return connection


def create_tables():
    """Initialize database tables with proper indexing and schemas."""
    connection = create_connection()
    cursor = connection.cursor()

    # Teachers table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS teachers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Students table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Predictions table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            school TEXT NOT NULL,
            enrolled INTEGER NOT NULL,
            released INTEGER NOT NULL,
            year INTEGER NOT NULL,
            month INTEGER NOT NULL,
            day INTEGER NOT NULL,
            category TEXT NOT NULL,
            confidence REAL NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Seed demo users if empty
    cursor.execute("SELECT COUNT(*) FROM teachers")
    if cursor.fetchone()[0] == 0:
        cursor.execute("""
            INSERT INTO teachers (name, email, password)
            VALUES ('Dr. Sarah Jenkins', 'teacher@school.edu', 'teacher123')
        """)

    cursor.execute("SELECT COUNT(*) FROM students")
    if cursor.fetchone()[0] == 0:
        cursor.execute("""
            INSERT INTO students (name, email, password)
            VALUES ('Alex Johnson', 'student@school.edu', 'student123')
        """)

    # Seed sample prediction records if table is empty
    cursor.execute("SELECT COUNT(*) FROM predictions")
    if cursor.fetchone()[0] == 0:
        sample_records = [
            ("01M015", 350, 28, 2026, 8, 15, "High", 94.2),
            ("01M019", 420, 75, 2026, 8, 16, "Medium", 88.5),
            ("01M020", 290, 85, 2026, 8, 17, "Low", 82.1),
            ("02M407", 510, 32, 2026, 8, 17, "High", 96.0),
            ("02M408", 480, 95, 2026, 8, 18, "Medium", 84.7),
            ("03M485", 310, 98, 2026, 8, 18, "Low", 79.4),
        ]
        cursor.executemany("""
            INSERT INTO predictions (school, enrolled, released, year, month, day, category, confidence)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, sample_records)

    connection.commit()
    connection.close()


def save_prediction(school, enrolled, released, year, month, day, category, confidence):
    """Save an attendance prediction to the database."""
    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO predictions
        (school, enrolled, released, year, month, day, category, confidence)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        str(school),
        int(enrolled),
        int(released),
        int(year),
        int(month),
        int(day),
        str(category),
        float(confidence)
    ))

    connection.commit()
    prediction_id = cursor.lastrowid
    connection.close()
    return prediction_id


def get_all_predictions():
    """
    Retrieve all predictions ordered by newest first.
    Returns list of tuples: (school, enrolled, released, year, month, day, category, confidence, id)
    """
    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT school, enrolled, released, year, month, day, category, confidence, id
        FROM predictions
        ORDER BY id DESC
    """)

    rows = cursor.fetchall()
    connection.close()

    return [
        (row["school"], row["enrolled"], row["released"], row["year"], 
         row["month"], row["day"], row["category"], row["confidence"], row["id"])
        for row in rows
    ]


def get_recent_predictions(limit=5):
    """Get the most recent N predictions."""
    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT school, enrolled, released, year, month, day, category, confidence, id
        FROM predictions
        ORDER BY id DESC
        LIMIT ?
    """, (limit,))

    rows = cursor.fetchall()
    connection.close()

    return [
        (row["school"], row["enrolled"], row["released"], row["year"], 
         row["month"], row["day"], row["category"], row["confidence"], row["id"])
        for row in rows
    ]


def get_dashboard_stats():
    """Compute aggregated summary statistics for the dashboard."""
    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT COUNT(*) FROM predictions")
    total_predictions = cursor.fetchone()[0]

    cursor.execute("SELECT AVG(confidence) FROM predictions")
    avg_conf = cursor.fetchone()[0]
    avg_confidence = round(avg_conf, 1) if avg_conf is not None else 0.0

    cursor.execute("SELECT COUNT(DISTINCT school) FROM predictions")
    total_schools = cursor.fetchone()[0]

    connection.close()

    distribution = get_prediction_distribution()
    total = total_predictions if total_predictions > 0 else 1

    high_pct = round((distribution["High"] / total) * 100, 1) if total_predictions > 0 else 0
    medium_pct = round((distribution["Medium"] / total) * 100, 1) if total_predictions > 0 else 0
    low_pct = round((distribution["Low"] / total) * 100, 1) if total_predictions > 0 else 0

    return {
        "predictions": total_predictions,
        "avg_confidence": avg_confidence,
        "total_schools": total_schools,
        "high_count": distribution["High"],
        "medium_count": distribution["Medium"],
        "low_count": distribution["Low"],
        "high_pct": high_pct,
        "medium_pct": medium_pct,
        "low_pct": low_pct
    }


def get_prediction_distribution():
    """Get count of predictions by category."""
    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT category, COUNT(*) as count
        FROM predictions
        GROUP BY category
    """)

    result = cursor.fetchall()
    connection.close()

    distribution = {
        "High": 0,
        "Medium": 0,
        "Low": 0
    }

    for row in result:
        cat = row["category"]
        if cat in distribution:
            distribution[cat] = row["count"]

    return distribution


def verify_user(role, email, password):
    """Verify login credentials for teachers or students."""
    connection = create_connection()
    cursor = connection.cursor()

    table = "teachers" if role == "teacher" else "students"
    cursor.execute(f"SELECT id, name, email FROM {table} WHERE email = ? AND password = ?", (email, password))
    user = cursor.fetchone()
    connection.close()

    if user:
        return {"id": user["id"], "name": user["name"], "email": user["email"], "role": role}
    return None


if __name__ == "__main__":
    create_tables()
    print("Database initialized successfully at:", DATABASE_NAME)
