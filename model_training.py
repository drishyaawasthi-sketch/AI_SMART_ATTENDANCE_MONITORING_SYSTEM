import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder

from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

import joblib


data = pd.read_csv("data/attendance_cleaned.csv")  

print(data.shape)
print(data.head())
print(data.info())
print(data.columns)


def attendance_category(value):
    if value >= 90:
        return "High"
    elif value >= 75:
        return "Medium"
    else:
        return "Low"

data["Attendance_Category"] = data["Attendance_Percentage"].apply(attendance_category)





X = data[
    [
        "School DBN",
        "Enrolled",
        "Released",
        "Year",
        "Month",
        "Day"
    ]
]

y = data["Attendance_Category"]


from sklearn.preprocessing import LabelEncoder

encoder = LabelEncoder()
X["School DBN"] = encoder.fit_transform(X["School DBN"])
target_encoder = LabelEncoder()
y = target_encoder.fit_transform(y)

from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print(X_train.shape)
print(X_test.shape)


linear_model = LinearRegression()

linear_model.fit(X_train, y_train)

y_pred= linear_model.predict(X_test)

lr_mae = mean_absolute_error(y_test, y_pred )
lr_mse = mean_squared_error(y_test, y_pred)
lr_rmse = lr_mse ** 0.5
lr_r2 = r2_score(y_test, y_pred)

print("\n===== Linear Regression =====")
print("MAE :", lr_mae)
print("MSE :", lr_mse)
print("RMSE:", lr_rmse)
print("R2 :", lr_r2)


random_forest = RandomForestRegressor(
    n_estimators=300,
    max_depth=20,
    min_samples_split=5,
    min_samples_leaf=2,
    random_state=42,
    n_jobs=-1
)

random_forest.fit(X_train, y_train)

y_pred = random_forest.predict(X_test)

rf_mae = mean_absolute_error(y_test, y_pred)
rf_mse = mean_squared_error(y_test, y_pred)
rf_rmse = rf_mse ** 0.5
rf_r2 = r2_score(y_test, y_pred)

print("\n===== Random Forest =====")
print("MAE :", rf_mae)
print("MSE :", rf_mse)
print("RMSE:", rf_rmse)
print("R2 :", rf_r2)


print("\n========== Model Comparison ==========")

print(f"Linear Regression R2 : {lr_r2:.4f}")
print(f"Random Forest R2     : {rf_r2:.4f}")

if rf_r2 > lr_r2:
    print("\nRandom Forest is the better model.")
else:
    print("\nLinear Regression is the better model.")


from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    classification_report
)


classifier = RandomForestClassifier(
    n_estimators=200,
    random_state=42,
    n_jobs=-1
)


classifier.fit(X_train, y_train)

y_pred = classifier.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)
print(f"\nAccuracy: {accuracy:.4f}")

cm = confusion_matrix(y_test, y_pred)
print("\nConfusion Matrix:")
print(cm)

report = classification_report(y_test, y_pred)
print("\nClassification Report:")
print(report)


import os
import joblib

os.makedirs("models", exist_ok=True)
joblib.dump(classifier, "models/attendance_classifier.pkl")
joblib.dump(encoder, "models/school_encoder.pkl")
joblib.dump(target_encoder, "models/target_encoder.pkl")

print("All model files saved successfully in models/ directory!")