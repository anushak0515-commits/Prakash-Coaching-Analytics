import pandas as pd
from pathlib import Path

# Project paths
DATA = Path("data")
OUTPUT = Path("Week 2/outputs")

# Load datasets
students = pd.read_csv(DATA / "p124_students (1).csv")
batches = pd.read_csv(DATA / "p124_batches (1).csv")
scores = pd.read_csv(DATA / "p124_test_scores (1).csv")

# Merge student and batch information
student_batch = pd.merge(
    students,
    batches,
    on="batch_id",
    how="left"
)

# Merge test scores with student information
df = pd.merge(
    scores,
    student_batch,
    on="student_id",
    how="left"
)

# Calculate percentage
df["percentage"] = (
    df["marks"] / df["max_marks"]
) * 100

# Student-wise performance
student_performance = df.groupby(
    ["student_id", "student_name", "batch_name"]
).agg(
    average_percentage=("percentage", "mean"),
    total_tests=("marks", "count"),
    total_marks=("marks", "sum")
).reset_index()

# Sort by average performance
student_performance = student_performance.sort_values(
    by="average_percentage",
    ascending=False
)

# Save result
student_performance.to_csv(
    OUTPUT / "student_performance.csv",
    index=False
)

print("STUDENT PERFORMANCE ANALYSIS")
print(student_performance.head(10))

print("\nStudent performance file saved successfully!")

# Identify students needing academic support

students_needing_support = student_performance[
    student_performance["average_percentage"] < 50
]

students_needing_support = students_needing_support.sort_values(
    by="average_percentage",
    ascending=True
)

# Save the results
students_needing_support.to_csv(
    OUTPUT / "students_needing_support.csv",
    index=False
)

print("\nSTUDENTS NEEDING ACADEMIC SUPPORT")
print(students_needing_support)

print("\nTotal students needing support:",
      len(students_needing_support))

# Batch-wise subject performance

batch_subject_performance = df.groupby(
    ["batch_name", "subject"]
).agg(
    average_marks=("marks", "mean"),
    average_percentage=("percentage", "mean"),
    total_tests=("marks", "count")
).reset_index()

# Sort by batch and subject
batch_subject_performance = batch_subject_performance.sort_values(
    by=["batch_name", "average_percentage"],
    ascending=[True, True]
)

# Save results
batch_subject_performance.to_csv(
    OUTPUT / "batch_subject_performance.csv",
    index=False
)

print("\nBATCH-WISE SUBJECT PERFORMANCE")
print(batch_subject_performance)

print("\nBatch-wise subject analysis saved successfully!")