
import pandas as pd
import random
from datetime import datetime, timedelta
from pathlib import Path

# Reproducible fictional data
random.seed(42)

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
RAW_DIR.mkdir(parents=True, exist_ok=True)

# --------------------------------
# 1. DEPARTMENTS DATA
# --------------------------------

departments = pd.DataFrame([
    ["D01", "Cardiology", 2, "Dr. Meera Rao"],
    ["D02", "Neurology", 3, "Dr. Vikram Shah"],
    ["D03", "Orthopedics", 1, "Dr. Anita Joshi"],
    ["D04", "Dermatology", 2, "Dr. Karan Mehta"],
    ["D05", "Pediatrics", 4, "Dr. Sneha Patil"]
], columns=[
    "department_id", "department_name",
    "floor_number", "department_head"
])

departments.to_csv(RAW_DIR / "departments.csv", index=False)


# --------------------------------
# 2. PATIENTS DATA
# --------------------------------

first_names = [
    "Aarav", "Anaya", "Rohan", "Isha", "Vivaan",
    "Diya", "Arjun", "Sara", "Kabir", "Meera",
    "Aditya", "Neha", "Rahul", "Priya", "Kunal"
]

last_names = [
    "Sharma", "Patil", "Mehta", "Joshi", "Desai",
    "Kulkarni", "Rao", "Shah", "More", "Singh"
]

cities = ["Pune", "Mumbai", "Nashik", "Nagpur", "Thane"]

patients = []

for i in range(1, 101):
    patients.append({
        "patient_id": f"P{i:03d}",
        "patient_name": f"{random.choice(first_names)} {random.choice(last_names)}",
        "age": random.randint(1, 85),
        "gender": random.choice(["Male", "Female", "Other"]),
        "city": random.choice(cities),
        "registration_date": (
            datetime(2024, 1, 1) +
            timedelta(days=random.randint(0, 700))
        ).date()
    })

patients = pd.DataFrame(patients)
patients.to_csv(RAW_DIR / "patients.csv", index=False)


# --------------------------------
# 3. DOCTORS DATA
# --------------------------------

doctor_names = [
    "Dr. Amit Shah", "Dr. Neha Joshi", "Dr. Rahul Desai",
    "Dr. Priya Rao", "Dr. Karan Mehta", "Dr. Sneha Patil",
    "Dr. Vikram Kulkarni", "Dr. Anjali More",
    "Dr. Ritesh Singh", "Dr. Pooja Sharma",
    "Dr. Nikhil Patil", "Dr. Kavita Shah",
    "Dr. Sameer Rao", "Dr. Riya Mehta", "Dr. Arjun Joshi"
]

doctors = []

for i, name in enumerate(doctor_names, start=1):
    department = departments.iloc[(i - 1) % 5]

    doctors.append({
        "doctor_id": f"DOC{i:02d}",
        "doctor_name": name,
        "department_id": department["department_id"],
        "experience_years": random.randint(2, 30),
        "consultation_fee": random.choice([500, 700, 800, 1000, 1200])
    })

doctors = pd.DataFrame(doctors)
doctors.to_csv(RAW_DIR / "doctors.csv", index=False)


# --------------------------------
# 4. APPOINTMENTS DATA
# --------------------------------

appointments = []

statuses = ["Completed", "Scheduled", "Cancelled", "No-Show"]

for i in range(1, 1001):
    doctor = doctors.sample(1).iloc[0]

    appointment_date = (
        datetime(2025, 1, 1) +
        timedelta(days=random.randint(0, 364))
    )

    appointments.append({
        "appointment_id": f"A{i:04d}",
        "patient_id": random.choice(patients["patient_id"].tolist()),
        "doctor_id": doctor["doctor_id"],
        "appointment_date": appointment_date.date(),
        "appointment_time": (
            datetime.min +
            timedelta(minutes=random.randint(9 * 60, 17 * 60))
        ).time().strftime("%H:%M:%S"),
        "status": random.choice(statuses),
        "consultation_fee": doctor["consultation_fee"]
    })

appointments = pd.DataFrame(appointments)

# Introduce intentional data-quality problems for ETL practice
appointments.loc[10, "status"] = "completed "
appointments.loc[20, "status"] = "CANCELLED"
appointments.loc[30, "consultation_fee"] = -500
appointments.loc[40, "patient_id"] = None
appointments.loc[50, "appointment_date"] = None
appointments.loc[60, "status"] = None

# Add one duplicate appointment
appointments = pd.concat(
    [appointments, appointments.iloc[[0]]],
    ignore_index=True
)

appointments.to_csv(RAW_DIR / "appointments.csv", index=False)


# --------------------------------
# 5. DISPLAY DATASET SUMMARY
# --------------------------------

print("Healthcare datasets generated successfully!")
print("------------------------------------------")

for file in RAW_DIR.glob("*.csv"):
    df = pd.read_csv(file)
    print(f"{file.name}: {df.shape[0]} rows, {df.shape[1]} columns")

print("------------------------------------------")
print("Files saved in:", RAW_DIR)
