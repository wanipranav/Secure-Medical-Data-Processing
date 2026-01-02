from pathlib import Path

# Project root = the folder that contains src/
ROOT_DIR = Path(__file__).resolve().parents[1]

DATA_DIR = ROOT_DIR / "data"
ARTIFACTS_DIR = ROOT_DIR / "artifacts"

RAW_CSV = DATA_DIR / "raw_heart_failure.csv"
PROCESSED_CSV = DATA_DIR / "processed_heart_failure.csv"

ENCRYPTED_OUTPUT = ARTIFACTS_DIR / "processed_heart_failure.csv.enc"
KEY_FILE = ARTIFACTS_DIR / "encryption.key"
