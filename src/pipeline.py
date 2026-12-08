
import pandas as pd
import json
import logging
import time
from pathlib import Path

# Set up project directories
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "output"

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s"
)


def extract_data():
    """Extract the original penguin dataset."""
    input_file = DATA_DIR / "penguins.csv"

    logging.info("Extracting penguin dataset...")

    df = pd.read_csv(input_file)

    logging.info(f"Extracted {len(df)} observations.")

    return df


def transform_data(df):
    """Clean and transform the penguin dataset."""

    logging.info("Transforming dataset...")

    original_rows = len(df)
    missing_before = df.isna().sum().to_dict()

    # Remove rows missing essential numerical measurements
    essential_columns = [
        "bill_length_mm",
        "bill_depth_mm",
        "flipper_length_mm",
        "body_mass_g"
    ]

    df = df.dropna(subset=essential_columns).copy()

    # Handle missing categorical values
    df["sex"] = df["sex"].fillna("Unknown")

    # Standardize text columns
    for column in ["species", "island", "sex"]:
        df[column] = df[column].astype(str).str.strip().str.title()

    # Create a new variable: body mass in kilograms
    df["body_mass_kg"] = df["body_mass_g"] / 1000

    # Reset row numbering
    df = df.reset_index(drop=True)

    logging.info(
        f"Removed {original_rows - len(df)} rows "
        "with missing essential measurements."
    )

    summary = {
        "original_rows": int(original_rows),
        "cleaned_rows": int(len(df)),
        "rows_removed": int(original_rows - len(df)),
        "missing_values_before": {
            key: int(value) for key, value in missing_before.items()
        },
        "missing_values_after": {
            key: int(value) for key, value in df.isna().sum().items()
        },
        "columns": list(df.columns),
        "species_counts": {
            key: int(value)
            for key, value in df["species"].value_counts().items()
        }
    }

    return df, summary


def load_data(df, summary):
    """Load cleaned data and summary into output storage."""

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    cleaned_file = OUTPUT_DIR / "cleaned_penguins.csv"
    summary_file = OUTPUT_DIR / "pipeline_summary.json"

    df.to_csv(cleaned_file, index=False)

    with open(summary_file, "w") as file:
        json.dump(summary, file, indent=4)

    logging.info(f"Cleaned dataset saved to {cleaned_file}")
    logging.info(f"Summary report saved to {summary_file}")


def run_pipeline():
    """Execute the complete ETL pipeline."""

    start_time = time.perf_counter()

    logging.info("Starting penguin ETL pipeline.")

    data = extract_data()
    cleaned_data, summary = transform_data(data)
    load_data(cleaned_data, summary)

    elapsed_time = time.perf_counter() - start_time

    logging.info("===== PIPELINE RUN METRICS =====")
    logging.info(f"Records read: {len(data)}")
    logging.info(f"Records rejected: {len(data) - len(cleaned_data)}")
    logging.info(f"Records written: {len(cleaned_data)}")
    logging.info(f"Elapsed time: {elapsed_time:.4f} seconds")
    logging.info("================================")

    logging.info("ETL pipeline completed successfully!")

if __name__ == "__main__":
    run_pipeline()
