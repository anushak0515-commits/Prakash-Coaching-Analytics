
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = Path(__file__).resolve().parent / "outputs"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# 1. Load datasets
interactions = pd.read_csv(DATA_DIR / "edutrack_interactions.csv")
students = pd.read_csv(DATA_DIR / "edutrack_students.csv")

print("DATASETS LOADED SUCCESSFULLY")
print("Interactions:", interactions.shape)
print("Students:", students.shape)

# 2. Merge datasets
df = interactions.merge(
    students[["student_id", "city", "profile", "joined_date"]],
    on="student_id",
    how="left",
    validate="many_to_one"
)

print("\nMERGED DATASET:", df.shape)

# 3. Data quality analysis
print("\nMISSING VALUES:")
print(df.isnull().sum())

print("\nDUPLICATE ROWS:", df.duplicated().sum())

# 4. Convert date columns
df["enrollment_date"] = pd.to_datetime(
    df["enrollment_date"], errors="coerce"
)

df["last_activity_date"] = pd.to_datetime(
    df["last_activity_date"], errors="coerce"
)

df["joined_date"] = pd.to_datetime(
    df["joined_date"], errors="coerce"
)

# 5. KPI calculations
total_interactions = len(df)
total_students = df["student_id"].nunique()
total_courses = df["course_id"].nunique()

completion_rate = (
    df["completed"].eq("Yes").mean() * 100
)

average_quiz_score = df["quiz_score"].mean()
average_completion = df["completion_pct"].mean()
average_hours = df["hours_spent"].mean()

print("\n========== KPI SUMMARY ==========")
print("Total Interactions:", total_interactions)
print("Unique Students:", total_students)
print("Unique Courses:", total_courses)
print("Completion Rate:", round(completion_rate, 2), "%")
print("Average Quiz Score:", round(average_quiz_score, 2))
print("Average Completion:", round(average_completion, 2), "%")
print("Average Learning Hours:", round(average_hours, 2))

# 6. Course-wise performance
course_performance = df.groupby("course_id").agg(
    total_interactions=("interaction_id", "count"),
    average_quiz_score=("quiz_score", "mean"),
    average_completion=("completion_pct", "mean"),
    completion_rate=(
        "completed",
        lambda x: x.eq("Yes").mean() * 100
    )
).round(2)

course_performance.to_csv(
    OUTPUT_DIR / "course_performance.csv"
)

# 7. Profile-wise analysis
profile_analysis = df.groupby("profile").agg(
    students=("student_id", "nunique"),
    average_quiz_score=("quiz_score", "mean"),
    average_completion=("completion_pct", "mean")
).round(2)

profile_analysis.to_csv(
    OUTPUT_DIR / "profile_analysis.csv"
)

# 8. Monthly interaction analysis
monthly_activity = (
    df.groupby(df["enrollment_date"].dt.to_period("M"))
    .size()
)

monthly_activity.index = monthly_activity.index.astype(str)

# 9. Save merged dataset
df.to_csv(
    OUTPUT_DIR / "merged_eda_dataset.csv",
    index=False
)

# 10. Chart 1 - Course completion rate
plt.figure(figsize=(10, 6))
course_performance["completion_rate"].plot(
    kind="bar",
    title="Course-wise Completion Rate"
)
plt.ylabel("Completion Rate (%)")
plt.xlabel("Course ID")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "chart1_course_completion.png")
plt.close()

# 11. Chart 2 - Average quiz scores
plt.figure(figsize=(10, 6))
course_performance["average_quiz_score"].plot(
    kind="bar",
    title="Course-wise Average Quiz Score"
)
plt.ylabel("Average Quiz Score")
plt.xlabel("Course ID")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "chart2_quiz_scores.png")
plt.close()

# 12. Chart 3 - Profile-wise performance
plt.figure(figsize=(10, 6))
profile_analysis["average_quiz_score"].plot(
    kind="bar",
    title="Profile-wise Average Quiz Score"
)
plt.ylabel("Average Quiz Score")
plt.xlabel("Student Profile")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "chart3_profile_performance.png")
plt.close()

# 13. Chart 4 - Monthly activity trend
plt.figure(figsize=(12, 6))
monthly_activity.plot(
    kind="line",
    marker="o",
    title="Monthly Enrollment Activity Trend"
)
plt.ylabel("Number of Interactions")
plt.xlabel("Month")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "chart4_monthly_activity.png")
plt.close()

# 14. Export KPI summary
kpi_summary = pd.DataFrame({
    "KPI": [
        "Total Interactions",
        "Unique Students",
        "Unique Courses",
        "Completion Rate (%)",
        "Average Quiz Score",
        "Average Completion (%)",
        "Average Learning Hours"
    ],
    "Value": [
        total_interactions,
        total_students,
        total_courses,
        round(completion_rate, 2),
        round(average_quiz_score, 2),
        round(average_completion, 2),
        round(average_hours, 2)
    ]
})

kpi_summary.to_csv(
    OUTPUT_DIR / "kpi_summary.csv",
    index=False
)

print("\nWEEK 2 EDA COMPLETED!")
print("All outputs saved inside Week 2/outputs")
