
import pandas as pd
import pytest

from telecom_ai.data.preprocessing import load_and_clean_data


def test_total_charges_converted_to_numeric(tmp_path):
    """Verify that TotalCharges is converted to numeric."""

    data = pd.DataFrame(
        {
            "tenure": [1, 12, 0],
            "TotalCharges": ["29.85", "1889.50", " "],
        }
    )

    dataset_path = tmp_path / "test_churn.csv"
    data.to_csv(dataset_path, index=False)

    result = load_and_clean_data(dataset_path)

    assert pd.api.types.is_numeric_dtype(result["TotalCharges"])
    assert result["TotalCharges"].tolist() == [29.85, 1889.50, 0.0]


def test_unexpected_missing_total_charges_raises_error(tmp_path):
    """Verify that missing charges for nonzero tenure are rejected."""

    data = pd.DataFrame(
        {
            "tenure": [1, 12],
            "TotalCharges": ["29.85", " "],
        }
    )

    dataset_path = tmp_path / "invalid_churn.csv"
    data.to_csv(dataset_path, index=False)

    with pytest.raises(ValueError, match="Unexpected missing values"):
        load_and_clean_data(dataset_path)


def test_original_dataset_records_are_preserved():
    """Verify that the original dataset is loaded without losing records."""

    df = load_and_clean_data()

    assert len(df) == 7043
    assert df["TotalCharges"].notna().all()
    assert (df["tenure"] == 0).sum() == 11
