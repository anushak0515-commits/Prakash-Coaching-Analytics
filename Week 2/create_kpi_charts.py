import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

OUTPUT = Path("Week 2/outputs")

# Load analysis files
batch = pd.read_csv(OUTPUT / "batch_performance.csv")
subject = pd.read_csv(OUTPUT / "subject_performance.csv")
monthly = pd.read_csv(OUTPUT / "monthly_performance.csv")
student = pd.read_csv(OUTPUT / "student_performance.csv")

# Chart 1: Batch performance
plt.figure(figsize=(9, 5))
plt.bar(batch["batch_name"], batch["average_marks"])
plt.title("Average Marks by Batch")
plt.xlabel("Batch")
plt.ylabel("Average Marks")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(OUTPUT / "chart1_batch_performance.png")
plt.close()

# Chart 2: Subject performance
plt.figure(figsize=(7, 5))
plt.bar(subject["subject"], subject["average_marks"])
plt.title("Average Marks by Subject")
plt.xlabel("Subject")
plt.ylabel("Average Marks")
plt.tight_layout()
plt.savefig(OUTPUT / "chart2_subject_performance.png")
plt.close()

# Chart 3: Monthly performance
plt.figure(figsize=(9, 5))
plt.plot(monthly["month"], monthly["average_marks"], marker="o")
plt.title("Monthly Test Performance Trend")
plt.xlabel("Month")
plt.ylabel("Average Marks")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(OUTPUT / "chart3_monthly_performance.png")
plt.close()

# Chart 4: Student performance distribution
plt.figure(figsize=(8, 5))
plt.hist(student["average_percentage"], bins=10, edgecolor="black")
plt.title("Student Performance Distribution")
plt.xlabel("Average Percentage")
plt.ylabel("Number of Students")
plt.tight_layout()
plt.savefig(OUTPUT / "chart4_student_distribution.png")
plt.close()

print("SUCCESS! All 4 KPI charts created.")