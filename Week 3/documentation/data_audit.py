import pandas as pd

df = pd.read_csv("data/da_edtech_enrollments.csv")

print(df.head())

print(df.shape)

print(df.columns)

print(df.dtypes)

print(df.isnull().sum())

print(df.duplicated().sum())

files = [
    "data/edutrack_students.csv",
    "data/edutrack_interactions.csv"
]

for file in files:
    print("\n================================")
    print("AUDITING:", file)
    print("================================")

    data = pd.read_csv(file)

    print("\nFirst 5 rows:")
    print(data.head())

    print("\nDataset shape:")
    print(data.shape)

    print("\nColumn names:")
    print(data.columns.tolist())

    print("\nData types:")
    print(data.dtypes)

    print("\nMissing values:")
    print(data.isnull().sum())

    print("\nDuplicate records:")
    print(data.duplicated().sum())


import pandas as pd

enrollments = pd.read_csv("data/da_edtech_enrollments.csv")
students = pd.read_csv("data/edutrack_students.csv")
interactions = pd.read_csv("data/edutrack_interactions.csv")

print("\nENROLLMENT STATISTICS")
print(enrollments.describe())


print("\nINTERACTION STATISTICS")
print(interactions.describe())

print("\nENROLLMENT CATEGORIES")
for col in ["course", "mode", "completed", "employment_outcome"]:
    print("\n", col)
    print(enrollments[col].value_counts(dropna=False))

print("\nINTERACTION CATEGORIES")
for col in ["device", "completed", "certificate_earned"]:
    print("\n", col)
    print(interactions[col].value_counts(dropna=False))

date_columns = {
    "enrollments": (enrollments, ["enrol_date"]),
    "students": (students, ["joined_date"]),
    "interactions": (
        interactions,
        ["enrollment_date", "last_activity_date"]
    )
}

print("\nDATE VALIDITY CHECK")

for dataset_name, (df, columns) in date_columns.items():
    for col in columns:
        dates = pd.to_datetime(df[col], errors="coerce")
        print(
            dataset_name,
            col,
            "Invalid dates:",
            dates.isna().sum()
        )

print("\nRANGE CHECKS")

for col in ["score_pct"]:
    print(col)
    print("Below 0:", (enrollments[col] < 0).sum())
    print("Above 100:", (enrollments[col] > 100).sum())

for col in ["completion_pct", "quiz_score", "rating"]:
    print(col)
    print("Below 0:", (interactions[col] < 0).sum())
    print("Above 100:", (interactions[col] > 100).sum())


print("\nSTUDENT ID CHECK")

print(
    "Enrollment student IDs:",
    enrollments["student_id"].nunique()
)

print(
    "Student master IDs:",
    students["student_id"].nunique()
)

print(
    "Interaction student IDs:",
    interactions["student_id"].nunique()
)

print("\nAUDIT COMPLETE")

enrollment_ids = set(enrollments["student_id"])
student_ids = set(students["student_id"])
interaction_ids = set(interactions["student_id"])

print("\nSTUDENT ID MATCHING REPORT")

print(
    "Enrollment IDs matching student records:",
    len(enrollment_ids.intersection(student_ids))
)

print(
    "Interaction IDs matching student records:",
    len(interaction_ids.intersection(student_ids))
)

print(
    "Enrollment IDs not found in student records:",
    len(enrollment_ids - student_ids)
)

print(
    "Interaction IDs not found in student records:",
    len(interaction_ids - student_ids)
)

print("\nSample enrollment IDs:")
print(list(enrollment_ids)[:10])

print("\nSample student IDs:")
print(list(student_ids)[:10])


def check_outliers(df, column):
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)

    IQR = Q3 - Q1

    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR

    outliers = df[
        (df[column] < lower) |
        (df[column] > upper)
    ]

    print("\nColumn:", column)
    print("Lower limit:", lower)
    print("Upper limit:", upper)
    print("Potential outliers:", len(outliers))


print("\nOUTLIER REPORT")

for column in ["fee_inr", "score_pct"]:
    check_outliers(enrollments, column)

for column in ["hours_spent", "quiz_score"]:
    check_outliers(interactions, column)


Q1 = interactions["hours_spent"].quantile(0.25)
Q3 = interactions["hours_spent"].quantile(0.75)
IQR = Q3 - Q1

upper_limit = Q3 + 1.5 * IQR

outliers = interactions[
    interactions["hours_spent"] > upper_limit
]

print("\nPOTENTIAL HOURS-SPENT OUTLIERS")
print("Total:", len(outliers))

print(
    outliers[
        ["interaction_id", "student_id", "course_id", "hours_spent"]
    ].sort_values("hours_spent", ascending=False)
)

print("\nCOMPLETION AND CERTIFICATE CHECK")

matching_status = (
    interactions["completed"] == interactions["certificate_earned"]
)

print("Matching rows:", matching_status.sum())
print("Different rows:", (~matching_status).sum())


print("\nHIGH HOURS-SPENT RECORDS")

high_hours = interactions[
    interactions["hours_spent"] > 51.0875
]

print("Total high-hour records:", len(high_hours))

print("\nHigh-hour records by course:")
print(high_hours["course_id"].value_counts())


print("\nDATE ORDER CHECK")

interactions["enrollment_date"] = pd.to_datetime(
    interactions["enrollment_date"], errors="coerce"
)

interactions["last_activity_date"] = pd.to_datetime(
    interactions["last_activity_date"], errors="coerce"
)

invalid_order = interactions[
    interactions["last_activity_date"] <
    interactions["enrollment_date"]
]

print("Last activity before enrollment:", len(invalid_order))

print("\nDASHBOARD FIELD AVAILABILITY")

for column in ["batch", "subject", "attendance"]:
    print(column, "available:", column in interactions.columns)
