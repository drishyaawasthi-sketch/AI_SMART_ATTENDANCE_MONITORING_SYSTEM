import sqlite3
import os

db_path = os.path.join(os.path.dirname(__file__), "database", "attendance.db")
if not os.path.exists(db_path):
    db_path = "attendance.db"

conn = sqlite3.connect(db_path)   
cursor = conn.cursor()

print("--- Database Table Stats ---")
try:
    cursor.execute("SELECT category, COUNT(*) FROM predictions GROUP BY category")
    print("Predictions by Category:", cursor.fetchall())

    cursor.execute("SELECT COUNT(*) FROM teachers")
    print("Teachers Count:", cursor.fetchone()[0])

    cursor.execute("SELECT COUNT(*) FROM students")
    print("Students Count:", cursor.fetchone()[0])
except Exception as e:
    print("Database inspection note:", e)

conn.close()