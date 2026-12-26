
import subprocess
import sys
import logging
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# Create logs folder if it doesn't exist
LOG_DIR = BASE_DIR / "logs"
LOG_DIR.mkdir(exist_ok=True)

# Configure logging
LOG_FILE = LOG_DIR / "etl_pipeline.log"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler(LOG_FILE, encoding="utf-8"),
        logging.StreamHandler()
    ],
    force=True
)

scripts = [
    "extract",
    "transform",
    "load"
]

logging.info("===== MEDITRACK ETL PIPELINE STARTED =====")

try:
    for script in scripts:

        logging.info("Running %s.py", script)

        subprocess.run(
            [sys.executable, "-m", f"src.{script}"],
            cwd=BASE_DIR,
            check=True
        )

        logging.info("%s.py completed successfully", script)

    logging.info("===== ETL PIPELINE COMPLETED SUCCESSFULLY =====")

except subprocess.CalledProcessError:
    logging.exception("ETL PIPELINE FAILED")

