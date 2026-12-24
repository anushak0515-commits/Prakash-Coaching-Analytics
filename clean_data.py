
import pandas as pd
import os

# 1. Define folder paths
data_folder = "data"
cleaned_folder = "cleaned data"

os.makedirs(cleaned_folder, exist_ok=True)

# 2. Load original datasets
enrollments = pd.read_csv(
    os.path.join(data_folder, "da_edtech_enrollments.csv")
)

students = pd.read_csv(
    os.path.join(data_folder, "edutrack_students.csv")
)

interactions = pd.read_csv(
    os.path.join(data_folder, "edutrack_interactions.csv")
)

print("Enrollments:", enrollments.shape)
print("Students:", students.shape)
print("Interactions:", interactions.shape)

# 3. Check missing values
print("\n--- MISSING VALUES ---")
print("\nEnrollments:\n", enrollments.isnull().sum())
print("\nStudents:\n", students.isnull().sum())
print("\nInteractions:\n", interactions.isnull().sum())

# 4. Convert date columns
enrollments["enrol_date"] = pd.to_datetime(
    enrollments["enrol_date"], errors="coerce"
)

students["joined_date"] = pd.to_datetime(
    students["joined_date"], errors="coerce"
)

interactions["enrollment_date"] = pd.to_datetime(
    interactions["enrollment_date"], errors="coerce"
)

interactions["last_activity_date"] = pd.to_datetime(
    interactions["last_activity_date"], errors="coerce"
)

print("\nDate columns converted successfully!")

# 5. Save cleaned datasets
enrollments.to_csv(
    os.path.join(cleaned_folder, "cleaned_enrollments.csv"),
    index=False
)

students.to_csv(
    os.path.join(cleaned_folder, "cleaned_students.csv"),
    index=False
)

interactions.to_csv(
    os.path.join(cleaned_folder, "cleaned_interactions.csv"),
    index=False
)

print("\nCleaned datasets saved successfully!")

# 6. Load cleaned datasets with date parsing
check_enrollments = pd.read_csv(
    os.path.join(cleaned_folder, "cleaned_enrollments.csv"),
    parse_dates=["enrol_date"]
)

check_students = pd.read_csv(
    os.path.join(cleaned_folder, "cleaned_students.csv"),
    parse_dates=["joined_date"]
)

check_interactions = pd.read_csv(
    os.path.join(cleaned_folder, "cleaned_interactions.csv"),
    parse_dates=["enrollment_date", "last_activity_date"]
)

# 7. Verify dataset sizes
print("\n--- VERIFY DATASETS ---")
print("Enrollments:", check_enrollments.shape)
print("Students:", check_students.shape)
print("Interactions:", check_interactions.shape)

# 8. Check duplicates
print("\n--- DUPLICATE CHECK ---")
print("Enrollments:", check_enrollments.duplicated().sum())
print("Students:", check_students.duplicated().sum())
print("Interactions:", check_interactions.duplicated().sum())

# 9. Check data types
print("\n--- DATA TYPES ---")
print("\nEnrollments:\n", check_enrollments.dtypes)
print("\nStudents:\n", check_students.dtypes)
print("\nInteractions:\n", check_interactions.dtypes)
# Check duplicate unique IDs

print("\n--- UNIQUE ID CHECK ---")

print("Enrollment IDs duplicated:",
      check_enrollments["enrol_id"].duplicated().sum())

print("Student IDs duplicated:",
      check_students["student_id"].duplicated().sum())

print("Interaction IDs duplicated:",
      check_interactions["interaction_id"].duplicated().sum())