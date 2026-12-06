# CSV to Excel Converter

## Project Description
A Python-based CSV to Excel Converter that automates data preparation and reporting using Pandas and OpenPyXL.

## Features
- Read CSV files.
- Clean and normalize column names.
- Handle missing values.
- Convert date columns.
- Rename columns.
- Export cleaned data into Excel (.xlsx).
- Command-line interface (CLI) support.
- Logging and error handling.

## Technologies Used
- Python
- Pandas
- OpenPyXL
- Argparse
- Logging

## How to Run

Install dependencies:

```bash
py -m pip install -r requirements.txt
```

Run the project:

```bash
py converter.py -i sample.csv -o output.xlsx
```

## Output
Generates a cleaned Excel file from the input CSV file.

## Author
Shaik Iqra Alfiya