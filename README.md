# MediTrack – Healthcare Appointment Analytics Pipeline

## 1. Project Overview

MediTrack is a Python-based ETL (Extract, Transform, Load) pipeline designed to process healthcare appointment data and store clean, structured information in a MySQL database.

The project simulates a hospital management environment containing patients, doctors, departments, and appointments.

It demonstrates how raw CSV datasets can be extracted, cleaned, transformed, validated, and loaded into a relational database for further analysis.

## 2. Project Objectives

- Extract data from multiple CSV files.
- Identify and handle missing values and duplicate records.
- Standardize inconsistent appointment statuses.
- Validate patient and doctor references.
- Handle invalid consultation fees.
- Load cleaned datasets into MySQL.
- Execute SQL queries for healthcare analytics.
- Automate the complete ETL workflow.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | ETL development |
| Pandas | Data extraction and transformation |
| MySQL | Relational database |
| SQLAlchemy | Python–database integration |
| PyMySQL | MySQL connectivity |
| VS Code | Development environment |
| Git & GitHub | Version control |

## 4. Project Architecture

```text
Raw CSV Files
     |
     v
Data Extraction
     |
     v
Data Transformation
     |
     v
Data Validation
     |
     v
Processed CSV Files
     |
     v
MySQL Database
     |
     v
SQL Analysis
```

## 5. Project Structure

```text
MediTrack_ETL_Project/
│
├── config/
│   └── db_config.py
│
├── data/
│   ├── raw/
│   └── processed/
│
├── logs/
│   └── etl_pipeline.log
│
├── sql/
│   └── analysis_queries.sql
│
├── src/
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   ├── main.py
│   ├── generate_data.py
│   └── test_connection.py
│
├── .gitignore
├── requirements.txt
└── README.md
```

## 6. Dataset Information

The project uses synthetic healthcare datasets.

| Dataset | Records |
|---|---:|
| Patients | 100 |
| Doctors | 15 |
| Departments | 5 |
| Raw Appointments | 1,001 |
| Clean Appointments | 998 |

### Dataset Columns

**Patients**
- patient_id
- patient_name
- age
- gender
- city
- registration_date

**Doctors**
- doctor_id
- doctor_name
- department_id
- experience_years
- consultation_fee

**Departments**
- department_id
- department_name
- floor_number
- department_head

**Appointments**
- appointment_id
- patient_id
- doctor_id
- appointment_date
- appointment_time
- status
- consultation_fee

## 7. ETL Process

### Step 1: Extract

- Read CSV files using Pandas.
- Inspect dataset dimensions and data types.
- Identify missing values and duplicate records.
- Examine inconsistent appointment statuses.

### Step 2: Transform

- Remove duplicate records.
- Handle missing and invalid values.
- Standardize appointment statuses.
- Validate patient and doctor references.
- Correct invalid consultation fees using doctor fee information.
- Generate appointment year, month, and day columns.
- Separate rejected appointment records.

### Step 3: Load

- Establish MySQL connectivity using SQLAlchemy.
- Load cleaned datasets into the `meditrack_db` database.
- Create four database tables:
  - patients
  - doctors
  - departments
  - appointments

### Step 4: SQL Analysis

Use SQL to analyse:

- Total appointments.
- Appointment status distribution.
- Patient distribution by city.
- Doctor appointment workload.
- Department-wise appointments.
- Consultation fee analysis.

## 8. How to Run the Project

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open the project

```bash
cd MediTrack_ETL_Project
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

### Step 4: Activate the environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Configure MySQL

Create the database:

```sql
CREATE DATABASE meditrack_db;
```

Configure your MySQL username, password, host, port, and database name in `config/db_config.py`.

Do not upload real database credentials to GitHub. Use environment variables or a local `.env` file.

### Step 7: Run the ETL pipeline

From the project root:

```bash
python src/main.py
```

## 9. Database Tables

The project loads four tables into MySQL:

- patients
- doctors
- departments
- appointments

## 10. Logging

The pipeline records execution information in:

```text
logs/etl_pipeline.log
```

Logs include pipeline start, execution of individual scripts, successful completion, and errors.

## 11. Key Learning Outcomes

- Practical understanding of ETL pipelines.
- Data cleaning and preprocessing using Pandas.
- Relational database integration.
- SQL querying and data aggregation.
- Python automation and error handling.
- Version control using Git and GitHub.

## 12. Future Enhancements

- Schedule automated ETL execution.
- Build a healthcare analytics dashboard.
- Add more advanced SQL analysis.
- Introduce automated data quality tests.

## 13. Author

Developed as a Data Engineering learning project using Python, Pandas, MySQL, and SQLAlchemy.
