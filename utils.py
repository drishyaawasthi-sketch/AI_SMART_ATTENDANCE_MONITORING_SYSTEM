"""
ML Utilities and Feature Processing Helper Functions
"""

def calculate_attendance_percentage(enrolled, released):
    """Calculate the net attendance percentage."""
    if enrolled <= 0:
        return 0.0
    present = max(0, enrolled - released)
    return round((present / enrolled) * 100.0, 2)


def get_attendance_tier(percentage):
    """Categorize attendance percentage into High, Medium, or Low."""
    if percentage >= 90.0:
        return "High"
    elif percentage >= 75.0:
        return "Medium"
    else:
        return "Low"


def format_date_features(year, month, day):
    """Return dictionary of formatted temporal features."""
    return {
        "year": int(year),
        "month": int(month),
        "day": int(day),
        "is_weekend": 1 if (day % 7 in [0, 6]) else 0
    }
