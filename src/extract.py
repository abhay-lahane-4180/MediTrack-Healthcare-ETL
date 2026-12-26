
import pandas as pd
from pathlib import Path

# Find the project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Location of raw CSV files
RAW_DIR = BASE_DIR / "data" / "raw"

# Extract all four datasets
patients = pd.read_csv(RAW_DIR / "patients.csv")
doctors = pd.read_csv(RAW_DIR / "doctors.csv")
departments = pd.read_csv(RAW_DIR / "departments.csv")
appointments = pd.read_csv(RAW_DIR / "appointments.csv")

# Display extraction summary
print("DATA EXTRACTION SUCCESSFUL")
print("---------------------------")

print("Patients:", patients.shape)
print("Doctors:", doctors.shape)
print("Departments:", departments.shape)
print("Appointments:", appointments.shape)

# Display first five records
print("\nPATIENTS DATA")
print(patients.head())

print("\nAPPOINTMENTS DATA")
print(appointments.head())


# --------------------------------
# DATA QUALITY INSPECTION
# --------------------------------

datasets = {
    "Patients": patients,
    "Doctors": doctors,
    "Departments": departments,
    "Appointments": appointments
}

for name, df in datasets.items():

    print(f"\n========== {name.upper()} ==========")

    # 1. Check column data types
    print("\nDATA TYPES:")
    print(df.dtypes)

    # 2. Check missing values
    print("\nMISSING VALUES:")
    print(df.isnull().sum())

    # 3. Check duplicate rows
    print("\nDUPLICATE ROWS:")
    print(df.duplicated().sum())

    # 4. Check dataset information
    print("\nDATASET INFORMATION:")
    print("Rows:", df.shape[0])
    print("Columns:", df.shape[1])

# Check appointment status categories
print("\nAPPOINTMENT STATUS VALUES:")
print(appointments["status"].value_counts(dropna=False))

# Check invalid consultation fees
print("\nINVALID CONSULTATION FEES:")
print(appointments[appointments["consultation_fee"] <= 0])
