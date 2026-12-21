
from pathlib import Path

import pandas as pd


DATASET_PATH = Path("data/raw/ibm/telco_customer_churn.csv")


def load_and_clean_data(
    dataset_path: Path = DATASET_PATH,
) -> pd.DataFrame:
    """Load the IBM Telco dataset and clean its TotalCharges column."""

    df = pd.read_csv(dataset_path)

    # Convert whitespace-only values to missing values.
    df["TotalCharges"] = df["TotalCharges"].replace(r"^\s*$", pd.NA, regex=True)

    # Convert TotalCharges from string to numeric.
    df["TotalCharges"] = pd.to_numeric(
        df["TotalCharges"],
        errors="coerce",
    )

    # Customers with zero tenure have no recorded total charges.
    zero_tenure_mask = df["tenure"] == 0
    df.loc[zero_tenure_mask, "TotalCharges"] = (
        df.loc[zero_tenure_mask, "TotalCharges"].fillna(0.0)
    )

    if df["TotalCharges"].isna().any():
        raise ValueError("Unexpected missing values in TotalCharges.")

    return df
