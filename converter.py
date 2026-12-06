
import pandas as pd
import argparse
import logging
import os

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s"
)

def convert_csv_to_excel(input_file, output_file):

    try:
        # Check input file
        if not os.path.isfile(input_file):
            raise FileNotFoundError(
                f"Input file not found: {input_file}"
            )

        logging.info("Reading CSV file...")

        # Read CSV
        df = pd.read_csv(input_file)

        # Clean column names
        df.columns = (
            df.columns.str.strip()
            .str.lower()
            .str.replace(" ", "_")
        )

        logging.info("Cleaning data...")

        # Remove duplicate rows
        df = df.drop_duplicates()

        # Handle missing values
        for column in df.columns:
            if pd.api.types.is_numeric_dtype(df[column]):
                df[column] = df[column].fillna(
                    df[column].median()
                )
            else:
                df[column] = df[column].fillna("Unknown")

        # Convert date columns
        for column in df.columns:
            if "date" in column:
                df[column] = pd.to_datetime(
                    df[column], errors="coerce"
                )

        # Rename columns
        df = df.rename(columns={
            "full_name": "Name",
            "joining_date": "Joining_Date"
        })

        logging.info("Exporting Excel file...")

        # Export to Excel
        df.to_excel(
            output_file,
            index=False,
            engine="openpyxl"
        )

        logging.info("Conversion completed successfully!")
        logging.info(f"Excel file saved at: {output_file}")

    except FileNotFoundError as error:
        logging.error(error)

    except pd.errors.EmptyDataError:
        logging.error("CSV file is empty.")

    except pd.errors.ParserError:
        logging.error("Invalid CSV format.")

    except PermissionError:
        logging.error("Permission denied. Close the Excel file if it is open.")

    except Exception as error:
        logging.error(f"Conversion failed: {error}")


# Command Line Interface
if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description="CSV to Excel Converter"
    )

    parser.add_argument(
        "-i", "--input",
        required=True,
        help="Input CSV file path"
    )

    parser.add_argument(
        "-o", "--output",
        required=True,
        help="Output Excel file path"
    )

    args = parser.parse_args()

    convert_csv_to_excel(args.input, args.output)
