"""
Attendance Prediction Inference Module
"""
import os
import joblib

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_DIR = os.path.join(BASE_DIR, "models")

MODEL_PATH = os.path.join(MODEL_DIR, "attendance_classifier.pkl")
SCHOOL_ENC_PATH = os.path.join(MODEL_DIR, "school_encoder.pkl")
TARGET_ENC_PATH = os.path.join(MODEL_DIR, "target_encoder.pkl")


def predict_attendance(school_code, enrolled, released, year, month, day):
    """
    Predict attendance category and confidence for a given school and date parameters.
    """
    if os.path.exists(MODEL_PATH) and os.path.exists(SCHOOL_ENC_PATH) and os.path.exists(TARGET_ENC_PATH):
        try:
            model = joblib.load(MODEL_PATH)
            school_encoder = joblib.load(SCHOOL_ENC_PATH)
            target_encoder = joblib.load(TARGET_ENC_PATH)

            encoded_school = school_encoder.transform([school_code])[0]
            features = [[encoded_school, enrolled, released, year, month, day]]
            
            prediction = model.predict(features)[0]
            category = target_encoder.inverse_transform([prediction])[0]
            proba = model.predict_proba(features)[0]
            confidence = round(max(proba) * 100, 2)

            return {
                "category": category,
                "confidence": confidence,
                "status": "success"
            }
        except Exception as e:
            return {"status": "error", "message": str(e)}

    # Heuristic fallback calculation
    if enrolled <= 0:
        pct = 0.0
    else:
        present = max(0, enrolled - released)
        pct = (present / enrolled) * 100.0

    if pct >= 88.0:
        cat = "High"
        conf = round(min(98.5, 82.0 + (pct - 88.0) * 1.3), 2)
    elif pct >= 74.0:
        cat = "Medium"
        conf = round(min(96.0, 78.0 + abs(pct - 81.0) * 1.1), 2)
    else:
        cat = "Low"
        conf = round(min(99.0, 84.0 + (74.0 - pct) * 0.7), 2)

    return {
        "category": cat,
        "confidence": conf,
        "status": "heuristic_fallback"
    }


if __name__ == "__main__":
    sample_result = predict_attendance("01M015", 400, 30, 2026, 8, 18)
    print("Sample Prediction Result:", sample_result)
