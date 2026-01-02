import pandas as pd
from config import RAW_CSV, PROCESSED_CSV, ENCRYPTED_OUTPUT, KEY_FILE, ARTIFACTS_DIR
from privacy import deidentify_and_mask, generate_or_load_key, encrypt_file

def main():
    ARTIFACTS_DIR.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(RAW_CSV)
    print("Loaded rows/cols:", df.shape)

    masked = deidentify_and_mask(df)
    print("After masking rows/cols:", masked.shape)
    print("Columns:", list(masked.columns))

    masked.to_csv(PROCESSED_CSV, index=False)

    key = generate_or_load_key(KEY_FILE)
    encrypt_file(PROCESSED_CSV, ENCRYPTED_OUTPUT, key)

    print("Saved processed CSV:", PROCESSED_CSV)
    print("Saved encrypted file:", ENCRYPTED_OUTPUT)
    print("Saved key file:", KEY_FILE)

if __name__ == "__main__":
    main()
