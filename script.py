"""Normalize price-list CSV exports and split them into smaller files.

Drop one or more CSV files into ./import, run this script and collect the
results from ./export. The original files are never modified.
"""
import os
from datetime import date

import pandas as pd

MAX_ROWS = 5000  # maximum rows per output file
SEPARATOR = ";"

PRICE_COLUMNS = [
    "Netto-Einkaufspreis (indiv., falls vorh.)",
    "Katalogpreis / empf. VK - VK Brutto Preis ./. Rabatt",
]
PACKAGING_COLUMN = "Gebindemenge / BMEcat Verpackungsmenge"
PRICE_DATE_COLUMN = "Preisdatum EK / Konditionsdatum"


def normalize_price(value):
    """Turn '1234,5678' into '1234.57': dot as decimal separator, two decimals."""
    if pd.isna(value) or str(value).strip() == "":
        return value
    number = float(str(value).replace(",", "."))
    return f"{number:.2f}"


def process_file(path, export_dir):
    """Clean one CSV file and write it to export_dir in parts of MAX_ROWS rows."""
    df = pd.read_csv(path, sep=SEPARATOR, dtype=str, keep_default_na=False)

    for column in PRICE_COLUMNS:
        df[column] = df[column].apply(normalize_price)

    # Keep only the first value of the packaging quantity ("10,5" -> "10")
    df[PACKAGING_COLUMN] = df[PACKAGING_COLUMN].str.split(",").str[0]

    # Stamp today's date as the price date
    df[PRICE_DATE_COLUMN] = date.today().strftime("%d.%m.%Y")

    stem = os.path.splitext(os.path.basename(path))[0]
    written = []
    for part, start in enumerate(range(0, len(df), MAX_ROWS), start=1):
        out_path = os.path.join(export_dir, f"{stem}_part{part}.csv")
        df.iloc[start:start + MAX_ROWS].to_csv(out_path, index=False, sep=SEPARATOR)
        written.append(out_path)
    return written


def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    import_dir = os.path.join(base_dir, "import")
    export_dir = os.path.join(base_dir, "export")
    os.makedirs(import_dir, exist_ok=True)
    os.makedirs(export_dir, exist_ok=True)

    files = sorted(f for f in os.listdir(import_dir) if f.lower().endswith(".csv"))
    if not files:
        print("No CSV files found in the import folder.")
        return

    for name in files:
        outputs = process_file(os.path.join(import_dir, name), export_dir)
        print(f"{name}: {len(outputs)} file(s) written to export/")


if __name__ == "__main__":
    main()
