import pandas as pd
import os

data_folder = "cleaned data"
report_folder = "reports"

os.makedirs(report_folder, exist_ok=True)

enrollments = pd.read_csv(
    os.path.join(data_folder, "cleaned_enrollments.csv")
)

students = pd.read_csv(
    os.path.join(data_folder, "cleaned_students.csv")
)

interactions = pd.read_csv(
    os.path.join(data_folder, "cleaned_interactions.csv")
)

print("DATA QUALITY REPORT")
print("===================")

print("\n1. DATASET OVERVIEW")

print("Enrollments:", enrollments.shape)
print("Students:", students.shape)
print("Interactions:", interactions.shape)


print("\n2. MISSING VALUE ANALYSIS")

datasets = {
    "Enrollments": enrollments,
    "Students": students,
    "Interactions": interactions
}

for name, df in datasets.items():

    print(f"\n{name}")

    missing = df.isnull().sum()

    for column, count in missing.items():

        percentage = (count / len(df)) * 100

        print(
            f"{column}: {count} missing "
            f"({percentage:.2f}%)"
        )

        

print("\n3. DUPLICATE RECORD ANALYSIS")

print(
    "Enrollments duplicate rows:",
    enrollments.duplicated().sum()
)

print(
    "Students duplicate rows:",
    students.duplicated().sum()
)

print(
    "Interactions duplicate rows:",
    interactions.duplicated().sum()
)

# 4. Data Type Analysis

print("\n4. DATA TYPE ANALYSIS")

for name, df in datasets.items():

    print(f"\n{name}")

    print(df.dtypes)