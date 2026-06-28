import pandas as pd
import numpy as np

# Set random seed for reproducibility
np.random.seed(42)

# Define dataset size
n_records = 200

# Generate fields
student_ids = [f"STU{str(i).zfill(3)}" for i in range(1, n_records + 1)]
genders = np.random.choice(["Male", "Female"], size=n_records, p=[0.48, 0.52])

# Study Hours: normally distributed around 12 hours, clipped between 2 and 25
study_hours = np.random.normal(loc=12, scale=4, size=n_records)
study_hours = np.clip(study_hours, 2, 25).round(1)

# Attendance: percentage between 60% and 100%, higher concentration near 90%
attendance = np.random.beta(a=5, b=1.5, size=n_records) * 100
attendance = np.clip(attendance, 50, 100).round(1)

# Sleep Hours: normally distributed around 7 hours, clipped between 4 and 10
sleep_hours = np.random.normal(loc=7, scale=1.2, size=n_records)
sleep_hours = np.clip(sleep_hours, 4, 10).round(1)

# Previous Score: between 40 and 100
previous_scores = np.random.normal(loc=70, scale=12, size=n_records)
previous_scores = np.clip(previous_scores, 40, 100).round(1)

# Internet Access: Yes/No
internet_access = np.random.choice(["Yes", "No"], size=n_records, p=[0.85, 0.15])

# Calculate Final Score with correlation to other variables:
# Final_Score = 0.35 * Previous_Score + 1.4 * Study_Hours + 0.28 * Attendance + 0.8 * Sleep_Hours + noise
final_score_base = (
    0.35 * previous_scores +
    1.4 * study_hours +
    0.28 * attendance +
    0.8 * sleep_hours +
    np.where(internet_access == "Yes", 2.0, 0.0) +
    np.random.normal(loc=-10, scale=3, size=n_records) # offset to fit score distribution
)

# Normalize/clip to fit [40, 100]
final_scores = np.clip(final_score_base, 40, 100).round(1)

# Create DataFrame
df = pd.DataFrame({
    "Student_ID": student_ids,
    "Gender": genders,
    "Study_Hours": study_hours,
    "Attendance": attendance,
    "Sleep_Hours": sleep_hours,
    "Previous_Score": previous_scores,
    "Internet_Access": internet_access,
    "Final_Score": final_scores
})

# Introduce some missing values (NaN) to test data cleaning
# We will inject 5 missing values in Study_Hours, 4 in Sleep_Hours, and 3 in Attendance
study_hours_nulls = np.random.choice(n_records, size=5, replace=False)
sleep_hours_nulls = np.random.choice(n_records, size=4, replace=False)
attendance_nulls = np.random.choice(n_records, size=3, replace=False)

df.loc[study_hours_nulls, "Study_Hours"] = np.nan
df.loc[sleep_hours_nulls, "Sleep_Hours"] = np.nan
df.loc[attendance_nulls, "Attendance"] = np.nan

# Introduce some duplicate rows (e.g., 3 duplicates)
duplicate_indices = np.random.choice(n_records, size=3, replace=False)
duplicates = df.iloc[duplicate_indices].copy()
# Append duplicates to the end
df = pd.concat([df, duplicates], ignore_index=True)

# Save to CSV
output_path = "/home/vishwaa/dev/Personal/Jeya-Internship/Exploratory Data Analysis (EDA) Project/student_performance.csv"
df.to_csv(output_path, index=False)
print(f"Dataset successfully generated and saved to {output_path}")
print(f"Shape: {df.shape}")
print(f"Null counts:\n{df.isnull().sum()}")
print(f"Duplicates: {df.duplicated().sum()}")
