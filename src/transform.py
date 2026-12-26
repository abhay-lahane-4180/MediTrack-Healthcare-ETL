
import pandas as pd
from pathlib import Path

# 1. Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)


# 2. Read raw datasets
patients = pd.read_csv(RAW_DIR / "patients.csv")
doctors = pd.read_csv(RAW_DIR / "doctors.csv")
departments = pd.read_csv(RAW_DIR / "departments.csv")
appointments = pd.read_csv(RAW_DIR / "appointments.csv")


# 3. Clean patients
patients = patients.drop_duplicates(subset="patient_id")

patients["age"] = pd.to_numeric(
    patients["age"], errors="coerce"
)

patients = patients[
    patients["age"].between(0, 120)
].copy()

patients["registration_date"] = pd.to_datetime(
    patients["registration_date"], errors="coerce"
)

patients = patients.dropna(
    subset=["patient_id", "patient_name", "registration_date"]
)


# 4. Clean departments
departments = departments.drop_duplicates(
    subset="department_id"
)

departments = departments.dropna(
    subset=["department_id", "department_name"]
)


# 5. Clean doctors
doctors = doctors.drop_duplicates(subset="doctor_id")

doctors["experience_years"] = pd.to_numeric(
    doctors["experience_years"], errors="coerce"
)

doctors["consultation_fee"] = pd.to_numeric(
    doctors["consultation_fee"], errors="coerce"
)

doctors = doctors.dropna(
    subset=[
        "doctor_id",
        "doctor_name",
        "department_id",
        "experience_years",
        "consultation_fee"
    ]
)

doctors = doctors[
    (doctors["experience_years"] >= 0) &
    (doctors["consultation_fee"] > 0)
].copy()

# Validate department references
doctors = doctors[
    doctors["department_id"].isin(departments["department_id"])
].copy()


# 6. Clean appointments
appointments = appointments.drop_duplicates(
    subset="appointment_id"
).copy()

appointments["appointment_date"] = pd.to_datetime(
    appointments["appointment_date"], errors="coerce"
)

# Store incomplete records separately
invalid_appointments = appointments[
    appointments["patient_id"].isna() |
    appointments["appointment_date"].isna()
].copy()

# Remove incomplete records
appointments = appointments.dropna(
    subset=["patient_id", "appointment_date"]
).copy()

# Validate patient IDs
appointments = appointments[
    appointments["patient_id"].isin(patients["patient_id"])
].copy()

# Validate doctor IDs
appointments = appointments[
    appointments["doctor_id"].isin(doctors["doctor_id"])
].copy()


# 7. Standardize appointment statuses
status_mapping = {
    "completed": "Completed",
    "scheduled": "Scheduled",
    "cancelled": "Cancelled",
    "no-show": "No-Show"
}

appointments["status"] = (
    appointments["status"]
    .fillna("Unknown")
    .str.strip()
    .str.lower()
    .map(status_mapping)
    .fillna("Unknown")
)


# 8. Validate consultation fees
doctor_fee_map = doctors.set_index(
    "doctor_id"
)["consultation_fee"]

appointments["consultation_fee"] = pd.to_numeric(
    appointments["consultation_fee"], errors="coerce"
)

invalid_fee = (
    appointments["consultation_fee"].isna() |
    (appointments["consultation_fee"] <= 0)
)

appointments.loc[invalid_fee, "consultation_fee"] = (
    appointments.loc[invalid_fee, "doctor_id"]
    .map(doctor_fee_map)
)

# Keep only valid fees
appointments = appointments[
    appointments["consultation_fee"] > 0
].copy()


# 9. Create analytical columns
appointments["appointment_year"] = (
    appointments["appointment_date"].dt.year
)

appointments["appointment_month"] = (
    appointments["appointment_date"].dt.month
)

appointments["appointment_day"] = (
    appointments["appointment_date"].dt.day_name()
)


# 10. Save cleaned datasets
patients.to_csv(
    PROCESSED_DIR / "patients_clean.csv", index=False
)

doctors.to_csv(
    PROCESSED_DIR / "doctors_clean.csv", index=False
)

departments.to_csv(
    PROCESSED_DIR / "departments_clean.csv", index=False
)

appointments.to_csv(
    PROCESSED_DIR / "appointments_clean.csv", index=False
)

invalid_appointments.to_csv(
    PROCESSED_DIR / "appointments_rejected.csv", index=False
)


# 11. Transformation summary
print("DATA TRANSFORMATION COMPLETED")
print("--------------------------------")

print("Patients:", patients.shape)
print("Doctors:", doctors.shape)
print("Departments:", departments.shape)
print("Appointments:", appointments.shape)

print("\nRejected incomplete appointments:",
      len(invalid_appointments))

print("\nMissing values in cleaned appointments:")
print(appointments.isnull().sum())

print("\nStandardized appointment statuses:")
print(appointments["status"].value_counts())

print("\nCleaned files saved in:", PROCESSED_DIR)
