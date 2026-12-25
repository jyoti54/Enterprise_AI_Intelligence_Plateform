import pandas as pd
import pytest

from telecom_ai.data.network_preprocessing import (
    preprocess_network_data,
)


@pytest.fixture
def network_df() -> pd.DataFrame:
    return pd.DataFrame(
        {
            "timestamp": ["2026-12-20 09:00:00"],
            "region": [" North "],
            "tower_id": [" TWR001 "],
            "latency_ms": ["45"],
            "download_speed_mbps": [85],
            "upload_speed_mbps": [25],
            "packet_loss_pct": [0.5],
            "active_users": [1200],
            "outage_minutes": [0],
        }
    )


def test_preprocess_valid_network_data(
    network_df: pd.DataFrame,
) -> None:
    result = preprocess_network_data(network_df)

    assert pd.api.types.is_datetime64_any_dtype(
        result["timestamp"]
    )
    assert pd.api.types.is_numeric_dtype(
        result["latency_ms"]
    )
    assert result.loc[0, "region"] == "North"
    assert result.loc[0, "tower_id"] == "TWR001"
    assert result.loc[0, "active_users"] == 1200
    assert result["active_users"].dtype == "int64"


def test_original_dataframe_is_preserved(
    network_df: pd.DataFrame,
) -> None:
    original = network_df.copy(deep=True)

    preprocess_network_data(network_df)

    pd.testing.assert_frame_equal(network_df, original)


def test_missing_required_column(
    network_df: pd.DataFrame,
) -> None:
    invalid_df = network_df.drop(columns=["latency_ms"])

    with pytest.raises(
        ValueError, match="Missing required columns"
    ):
        preprocess_network_data(invalid_df)


def test_empty_network_dataset(
    network_df: pd.DataFrame,
) -> None:
    empty_df = network_df.iloc[0:0]

    with pytest.raises(ValueError, match="empty"):
        preprocess_network_data(empty_df)


def test_missing_metric_value(
    network_df: pd.DataFrame,
) -> None:
    network_df.loc[0, "latency_ms"] = None

    with pytest.raises(ValueError, match="missing values"):
        preprocess_network_data(network_df)


@pytest.mark.parametrize("column", ["region", "tower_id"])
def test_blank_identifiers(
    network_df: pd.DataFrame,
    column: str,
) -> None:
    network_df.loc[0, column] = "   "

    with pytest.raises(ValueError, match="blank"):
        preprocess_network_data(network_df)


@pytest.mark.parametrize(
    ("column", "value", "message"),
    [
        ("latency_ms", -1, "negative"),
        ("download_speed_mbps", -10, "negative"),
        ("packet_loss_pct", 101, "between 0 and 100"),
        ("outage_minutes", 61, "cannot exceed 60"),
        ("active_users", 1200.5, "whole numbers"),
    ],
)
def test_invalid_metric_ranges(
    network_df: pd.DataFrame,
    column: str,
    value: float,
    message: str,
) -> None:
    network_df[column] = value

    with pytest.raises(ValueError, match=message):
        preprocess_network_data(network_df)


def test_invalid_timestamp(
    network_df: pd.DataFrame,
) -> None:
    network_df.loc[0, "timestamp"] = "invalid-date"

    with pytest.raises(ValueError):
        preprocess_network_data(network_df)


def test_invalid_numeric_metric(
    network_df: pd.DataFrame,
) -> None:
    network_df.loc[0, "latency_ms"] = "invalid"

    with pytest.raises(ValueError):
        preprocess_network_data(network_df)