import json
from pathlib import Path

import pandas as pd

from src.pipeline import transform_data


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


def test_body_mass_is_converted_from_grams_to_kilograms():
    """A 4,500 g penguin should have a transformed body mass of 4.5 kg."""
    sample = pd.DataFrame(
        {
            "species": ["Adelie"],
            "island": ["Torgersen"],
            "bill_length_mm": [39.1],
            "bill_depth_mm": [18.7],
            "flipper_length_mm": [181],
            "body_mass_g": [4500],
            "sex": ["MALE"],
            "year": [2007],
        }
    )

    transformed, _ = transform_data(sample)

    assert transformed.loc[0, "body_mass_kg"] == 4.5
