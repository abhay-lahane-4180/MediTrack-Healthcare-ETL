

import pandas as pd
from pathlib import Path

from config.db_config import engine

# 1. Define processed data folder
BASE_DIR = Path(__file__).resolve().parent.parent

PROCESSED_DIR = BASE_DIR / "data" / "processed"


# 2. Define datasets and MySQL table names
datasets = {
    "patients": "patients_clean.csv",
    "doctors": "doctors_clean.csv",
    "departments": "departments_clean.csv",
    "appointments": "appointments_clean.csv"
}


# 3. Load each CSV into MySQL
try:

    for table_name, file_name in datasets.items():

        file_path = PROCESSED_DIR / file_name

        # Read cleaned CSV
        df = pd.read_csv(file_path)

        # Insert DataFrame into MySQL
        df.to_sql(
            name=table_name,
            con=engine,
            if_exists="replace",
            index=False,
            chunksize=500
        )

        print(
            f"{table_name} table loaded successfully: "
            f"{len(df)} records"
        )

    print("\nALL DATASETS LOADED SUCCESSFULLY!")

except Exception as error:

    print("\nDATA LOADING FAILED!")
    print(error)
