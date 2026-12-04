# CSV price-list autocorrector

A small Python tool that cleans supplier price-list exports and splits them into files a client's system can import. Built for a client who wanted one folder and one command, with nothing new to learn.

## The brief

- Drop a CSV export into a folder, run one program, collect the corrected files.
- Never touch the original file.
- Keep the same CSV format (semicolon-separated) on the way out.
- Split big files so no output file goes over the row limit.

## What it does

| Column | Before | After |
|---|---|---|
| Net purchase price, catalog price | `48,6666` | `48.67` (dot as decimal separator, two decimals) |
| Packaging quantity | `200,000` | `200` (first value only) |
| Price date | `01.01.2024` | today's date, `dd.mm.yyyy` |

Each input file is written to `export/` in parts of up to 5,000 rows (`MAX_ROWS` in `script.py`): `price_list_part1.csv`, `price_list_part2.csv` and so on.

## Usage

```bash
pip install -r requirements.txt

# 1. Put one or more CSV files in import/
mkdir -p import
cp sample/price_list_example.csv import/

# 2. Run the tool
python script.py

# 3. Pick up the results in export/
```

`sample/price_list_example.csv` holds made-up data so you can try it right away.

## Privacy

Real client files never go into this repository: `.gitignore` excludes everything in `import/` and `export/`.

## Stack

Python 3 and pandas.
