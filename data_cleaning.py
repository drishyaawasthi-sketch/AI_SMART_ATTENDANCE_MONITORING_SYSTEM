import pandas as pd

data = pd.read_csv("dataset/attendance_data.csv")

print("Dataset Shape:")
print(data.shape)

print("\nColumn Names:")
print(data.columns)

print("\nInformation:")
print(data.info())

print("\nMissing Values:")
print(data.isnull().sum())

print("\nDuplicate Rows:")
print(data.duplicated().sum())


data["Date"] = pd.to_datetime(data["Date"], format="%Y%m%d")

data["Year"] = data["Date"].dt.year
data["Month"] = data["Date"].dt.month
data["Day"] = data["Date"].dt.day
data["DayOfWeek"] = data["Date"].dt.day_name()

print("\nFirst Five Rows:")
print(data.head())


invalid_rows = data[
    data["Enrolled"] != (data["Present"] + data["Absent"] + data["Released"])
]

print("\nNumber of Invalid Rows:", len(invalid_rows))

data["Attendance_Percentage"] = (
    data["Present"] / data["Enrolled"]
) * 100


day_mapping = {
    "Monday": 0,
    "Tuesday": 1,
    "Wednesday": 2,
    "Thursday": 3,
    "Friday": 4,
    "Saturday": 5,
    "Sunday": 6
}

data["DayOfWeek"] = data["DayOfWeek"].map(day_mapping)

print("\nUpdated Dataset:")
print(data.head())



data.drop(columns=['DayOfWeek'], inplace=True)
print(data.columns)



data.to_csv("dataset/attendance_cleaned.csv", index=False)

print("\nCleaned dataset saved successfully!")



