import os
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
INPUT_DIR = DATA_DIR / "input"
OUTPUT_DIR = DATA_DIR / "output"
LOGS_DIR = BASE_DIR / "logs"
CONFIG_DIR = BASE_DIR / "config"

# Default file names
INPUT_FILE = INPUT_DIR / "tax_data.xlsx"
OUTPUT_EXCEL = OUTPUT_DIR / "cleaned_tax_data.xlsx"
OUTPUT_SUMMARY = OUTPUT_DIR / "summary_report.txt"
OUTPUT_DASHBOARD = OUTPUT_DIR / "tax_dashboard.png"
OUTPUT_PDF = OUTPUT_DIR / "tax_report.pdf"
LOG_FILE = LOGS_DIR / "automation.log"

# Email settings (will be loaded from .env)
EMAIL_SENDER = os.getenv("EMAIL_SENDER", "your_email@gmail.com")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD", "your_app_password")
EMAIL_RECEIVER = os.getenv("EMAIL_RECEIVER", "client_email@gmail.com")

# Selenium settings
PORTAL_URL = os.getenv("PORTAL_URL", "https://ura.go.ug/")
PORTAL_USERNAME = os.getenv("PORTAL_USERNAME", "your_username")
PORTAL_PASSWORD = os.getenv("PORTAL_PASSWORD", "your_password")

# Field IDs for the portal (customize these)
FIELD_IDS = {
    "tin": "tinNumber",
    "vat_amount": "vatAmount",
    "period": "filingPeriod",
    "ntrs_code": "ntrsCode",
    "submit_btn": "submitBtn",
    "new_entry_btn": "newEntryBtn"
}