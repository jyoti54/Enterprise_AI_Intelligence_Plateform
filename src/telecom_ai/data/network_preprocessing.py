from pathlib import Path

import pandas as pd

NETWORK_DATA_PATH = Path(
    "data/raw/network/network_performance.csv"
)

REQUIRED_COLUMNS = [
    "timestamp",
    "region",
    "tower_id",
    "latency_ms",
    "download_speed_mbps",
    "upload_speed_mbps",
    "packet_loss_pct",
    "active_users",
    "outage_minutes",
]

NUMERIC_COLUMNS = [
    "latency_ms",
    "download_speed_mbps",
    "upload_speed_mbps",
    "packet_loss_pct",
    "active_users",
    "outage_minutes",
]


def preprocess_network_data(
    df: pd.DataFrame,
) -> pd.DataFrame:
    """Validate and preprocess network telemetry."""

    missing_columns = set(REQUIRED_COLUMNS) - set(df.columns)

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {sorted(missing_columns)}"
        )

    if df.empty:
        raise ValueError("Network dataset is empty.")

    cleaned_df = df.copy()

    cleaned_df["timestamp"] = pd.to_datetime(
        cleaned_df["timestamp"],
        errors="raise",
    )

    for column in NUMERIC_COLUMNS:
        cleaned_df[column] = pd.to_numeric(
            cleaned_df[column],
            errors="raise",
        )

    if cleaned_df[REQUIRED_COLUMNS].isna().any().any():
        raise ValueError(
            "Network dataset contains missing values."
        )

    for column in ["region", "tower_id"]:
        cleaned_df[column] = (
            cleaned_df[column].astype("string").str.strip()
        )

        if cleaned_df[column].eq("").any():
            raise ValueError(
                f"{column} cannot be blank."
            )

    for column in NUMERIC_COLUMNS:
        if (cleaned_df[column] < 0).any():
            raise ValueError(
                f"{column} cannot contain negative values."
            )

    if (cleaned_df["packet_loss_pct"] > 100).any():
        raise ValueError(
            "packet_loss_pct must be between 0 and 100."
        )

    if (cleaned_df["outage_minutes"] > 60).any():
        raise ValueError(
            "outage_minutes cannot exceed 60 per hour."
        )

    if (
        cleaned_df["active_users"] % 1 != 0
    ).any():
        raise ValueError(
            "active_users must contain whole numbers."
        )

    cleaned_df["active_users"] = (
        cleaned_df["active_users"].astype("int64")
    )

    return cleaned_df


def load_network_data(
    file_path: Path = NETWORK_DATA_PATH,
) -> pd.DataFrame:
    """Load and validate network telemetry."""

    df = pd.read_csv(file_path)

    return preprocess_network_data(df)