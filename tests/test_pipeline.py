import json
from pathlib import Path

import pandas as pd

import src.pipeline as pipeline


def sample_penguins():
    """Create a small, fixed dataset for testing."""
    return pd.DataFrame({
        "species": [" adelie ", "Chinstrap"],
        "island": ["Torgersen", "Dream"],
        "bill_length_mm": [39.1, 46.5],
        "bill_depth_mm": [18.7, 17.9],
        "flipper_length_mm": [181, 192],
        "body_mass_g": [4500, 3700],
        "sex": [None, "FEMALE"],
        "year": [2007, 2008],
    })


def test_extraction_reads_expected_dataset():
    """Extraction reads the supplied 344-row penguin dataset."""
    df = pipeline.extract_data()

    assert len(df) == 344
    assert "species" in df.columns
    assert "body_mass_g" in df.columns


def test_transformation_converts_mass_and_standardizes_text():
    """Body mass is converted to kg and text is standardized."""
    df = sample_penguins()

    cleaned, summary = pipeline.transform_data(df)

    assert cleaned.loc[0, "body_mass_kg"] == 4.5
    assert cleaned.loc[0, "species"] == "Adelie"
    assert cleaned.loc[0, "island"] == "Torgersen"


def test_missing_data_is_handled_correctly():
    """Rows missing essential measurements are removed."""
    df = sample_penguins()
    df.loc[1, "body_mass_g"] = None

    cleaned, summary = pipeline.transform_data(df)

    assert len(cleaned) == 1
    assert summary["rows_removed"] == 1
    assert cleaned["sex"].iloc[0] == "Unknown"


def test_loading_saves_expected_files(tmp_path, monkeypatch):
    """Loading creates a CSV and JSON with expected contents."""
    monkeypatch.setattr(pipeline, "OUTPUT_DIR", tmp_path)

    df = sample_penguins()
    cleaned, summary = pipeline.transform_data(df)

    pipeline.load_data(cleaned, summary)

    csv_file = tmp_path / "cleaned_penguins.csv"
    json_file = tmp_path / "pipeline_summary.json"

    assert csv_file.exists()
    assert json_file.exists()

    saved_df = pd.read_csv(csv_file)
    assert len(saved_df) == 2
    assert "body_mass_kg" in saved_df.columns

    with open(json_file) as file:
        saved_summary = json.load(file)

    assert saved_summary["cleaned_rows"] == 2


def test_complete_pipeline_produces_expected_output(tmp_path, monkeypatch):
    """The full ETL pipeline produces the expected saved results."""
    monkeypatch.setattr(pipeline, "OUTPUT_DIR", tmp_path)

    pipeline.run_pipeline()

    csv_file = tmp_path / "cleaned_penguins.csv"
    json_file = tmp_path / "pipeline_summary.json"

    assert csv_file.exists()
    assert json_file.exists()

    cleaned = pd.read_csv(csv_file)

    with open(json_file) as file:
        summary = json.load(file)

    assert len(cleaned) == 342
    assert summary["original_rows"] == 344
    assert summary["cleaned_rows"] == 342
    assert summary["rows_removed"] == 2
