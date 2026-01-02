from __future__ import annotations
import pandas as pd
from cryptography.fernet import Fernet
from pathlib import Path


def ensure_dir(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)


def generate_or_load_key(key_path: Path) -> bytes:
    """
    Generates a symmetric key once and stores it in artifacts/.
    (Encryption-at-rest demo; in real systems keys live in KMS/Key Vault.)
    """
    ensure_dir(key_path.parent)
    if key_path.exists():
        return key_path.read_bytes()
    key = Fernet.generate_key()
    key_path.write_bytes(key)
    return key


def deidentify_and_mask(df: pd.DataFrame) -> pd.DataFrame:
    """
    HIPAA-style *demo* privacy layer:
    - Enforce "no direct identifiers" columns
    - Mask quasi-identifiers (age rounding)
    - Keep clinical features intact for ML usefulness
    """
    df = df.copy()

    # Drop any accidental direct identifiers if present
    direct_id_cols = {"name", "email", "phone", "ssn", "address", "patient_id", "mrn"}
    cols_lower = {c.lower(): c for c in df.columns}
    to_drop = [cols_lower[c] for c in cols_lower if c in direct_id_cols]
    if to_drop:
        df.drop(columns=to_drop, inplace=True)

    # Heart failure dataset has 'age' (float). We'll bucket it to reduce identifiability.
    if "age" in df.columns:
        df["age_bucket"] = (df["age"] // 5 * 5).astype(int)  # 5-year buckets
        df.drop(columns=["age"], inplace=True)

    # Example: clamp extreme values (optional safety)
    # (Not required, but shows privacy-preserving transform patterns.)
    for col in ["creatinine_phosphokinase", "platelets", "serum_creatinine", "serum_sodium"]:
        if col in df.columns:
            df[col] = df[col].clip(lower=df[col].quantile(0.01), upper=df[col].quantile(0.99))

    return df


def encrypt_file(input_path: Path, output_path: Path, key: bytes) -> None:
    """
    Encrypts a file's bytes and writes an encrypted .enc file.
    """
    ensure_dir(output_path.parent)
    f = Fernet(key)
    data = input_path.read_bytes()
    encrypted = f.encrypt(data)
    output_path.write_bytes(encrypted)


def decrypt_bytes(encrypted_path: Path, key: bytes) -> bytes:
    """
    Decrypts an encrypted file and returns raw bytes (for controlled re-use).
    """
    f = Fernet(key)
    encrypted = encrypted_path.read_bytes()
    return f.decrypt(encrypted)
