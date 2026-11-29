import pandas as pd
from pathlib import Path
import json

def test_cleaned_dataset_exists():
    assert Path("output/cleaned_penguins.csv").exists()

def test_summary_exists():
    assert Path("output/pipeline_summary.json").exists()

def test_cleaned_data_has_no_missing_values():
    df = pd.read_csv("output/cleaned_penguins.csv")
    assert df.isna().sum().sum() == 0

def test_row_counts():
    with open("output/pipeline_summary.json") as f:
        summary = json.load(f)

    assert summary["original_rows"] == 344
    assert summary["cleaned_rows"] == 342