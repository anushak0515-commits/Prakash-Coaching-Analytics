
import pandas as pd

# Step 1: Load attendance dataset
df = pd.read_csv("data/p124_attendance (1).csv")

print("ATTENDANCE DATA INVESTIGATION")
print("-----------------------------")

# Step 2: Dataset overview
print("\nTotal records:", len(df))
print("Total students:", df["student_id"].nunique())

# Step 3: Monthly record counts
print("\nMONTHLY RECORD COUNTS")
print(df["month"].value_counts().sort_index())

# Step 4: Exact duplicate records
print("\nExact duplicate records:", df.duplicated().sum())

# Step 5: Repeated student-month records
print(
    "\nRepeated student-month records:",
    df.duplicated(
        subset=["student_id", "month"],
        keep=False
    ).sum()
)

# Step 6: July investigation
july = df[df["month"] == "2026-07"]

july_summary = july.groupby("student_id").agg(
    records=("month", "count"),
    total_attended=("classes_attended", "sum"),
    total_held=("classes_held", "sum")
)

print("\nJULY INVESTIGATION")
print(july_summary.head(10))

print(
    "\nStudents with two July records:",
    (july_summary["records"] == 2).sum()
)

print(
    "\nStudents with July attendance above 24:",
    (july_summary["total_attended"] > 24).sum()
)

# Step 7: Save investigation report
july_summary.to_csv(
    "Week 2/outputs/july_attendance_investigation.csv"
)

print("\nInvestigation completed successfully!")


# Step 8: Identify exact duplicate records

exact_duplicates = df[df.duplicated(keep=False)]

print("\nEXACT DUPLICATE RECORDS")
print(exact_duplicates.to_string(index=False))

print("\nTotal duplicate rows:")
print(len(exact_duplicates))

# Step 9: Save duplicate records separately

exact_duplicates.to_csv(
    "Week 2/outputs/exact_attendance_duplicates.csv",
    index=False
)

print("\nDuplicate investigation saved successfully!")
