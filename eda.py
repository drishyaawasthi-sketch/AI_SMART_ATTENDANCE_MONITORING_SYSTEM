import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("data/attendance_cleaned.csv")

plt.figure(figsize=(8, 5))

plt.boxplot(data["Present"])

plt.title("Box Plot of Present Students")
plt.ylabel("Number of Present Students")

plt.show()


plt.figure(figsize=(8, 5))

plt.hist(data["Present"], bins=30)

plt.title("Distribution of Present Students")
plt.xlabel("Present Students")
plt.ylabel("Frequency")

plt.show()


import seaborn as sns

plt.figure(figsize=(8,6))

numeric_data = data.select_dtypes(include=["int64", "float64"])

sns.heatmap(
    numeric_data.corr(),
    annot=True,
    cmap="Blues",
    fmt=".2f"
)

plt.title("Correlation Heatmap")

plt.show()


monthly = data.groupby(["Year", "Month"])["Present"].mean().reset_index()

labels = monthly["Year"].astype(str) + "-" + monthly["Month"].astype(str)

plt.figure(figsize=(10,5))
plt.plot(labels, monthly["Present"], marker="o")

plt.title("Average Monthly Attendance")
plt.xlabel("Month")
plt.ylabel("Average Present Students")

plt.xticks(rotation=45)
plt.tight_layout()
plt.grid(True)

plt.show()


data["Attendance_Percentage"] = (data["Present"] / data["Enrolled"]) * 100

plt.figure(figsize=(8,5))
plt.hist(data["Attendance_Percentage"], bins=30)

plt.title("Distribution of Attendance Percentage")
plt.xlabel("Attendance Percentage")
plt.ylabel("Frequency")

plt.grid(alpha=0.3)

plt.show()


school_attendance = data.groupby("School DBN")["Attendance_Percentage"].mean()

top10 = school_attendance.sort_values(ascending=False).head(10)

plt.figure(figsize=(10,5))

plt.bar(top10.index, top10.values)

plt.title("Top 10 Schools by Average Attendance")
plt.xlabel("School")
plt.ylabel("Attendance Percentage")

plt.xticks(rotation=45)

plt.tight_layout()

plt.show()