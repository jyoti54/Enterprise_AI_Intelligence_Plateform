import pandas as pd
import pytest

from telecom_ai.services.network_analysis import (
    analyze_network_observations,
    analyze_regions,
    analyze_towers,
)


@pytest.fixture
def network_data() -> pd.DataFrame:
    return pd.DataFrame(
        {
            "region": ["North", "North", "North", "South"],
            "tower_id": ["TWR001", "TWR001", "TWR002", "TWR003"],
            "latency_ms": [45, 120, 80, 50],
            "packet_loss_pct": [0.5, 4.0, 1.5, 0.8],
            "download_speed_mbps": [85, 30, 55, 80],
            "outage_minutes": [0, 10, 2, 0],
        }
    )


def test_observation_classification(
    network_data: pd.DataFrame,
) -> None:
    result = analyze_network_observations(network_data)

    assert result["health_status"].tolist() == [
        "healthy",
        "critical",
        "degraded",
        "healthy",
    ]


def test_original_dataframe_unchanged(
    network_data: pd.DataFrame,
) -> None:
    original = network_data.copy(deep=True)

    analyze_network_observations(network_data)

    pd.testing.assert_frame_equal(network_data, original)


def test_tower_health_uses_worst_observation(
    network_data: pd.DataFrame,
) -> None:
    analyzed = analyze_network_observations(network_data)
    towers = analyze_towers(analyzed).set_index("tower_id")

    assert towers.loc["TWR001", "tower_health"] == "critical"
    assert towers.loc["TWR002", "tower_health"] == "degraded"
    assert towers.loc["TWR003", "tower_health"] == "healthy"


def test_tower_aggregation_metrics(
    network_data: pd.DataFrame,
) -> None:
    analyzed = analyze_network_observations(network_data)
    towers = analyze_towers(analyzed).set_index("tower_id")

    tower = towers.loc["TWR001"]

    assert tower["observation_count"] == 2
    assert tower["avg_latency_ms"] == pytest.approx(82.5)
    assert tower["avg_packet_loss_pct"] == pytest.approx(2.25)
    assert tower["avg_download_speed_mbps"] == pytest.approx(57.5)
    assert tower["total_outage_minutes"] == 10


def test_regional_tower_count(
    network_data: pd.DataFrame,
) -> None:
    analyzed = analyze_network_observations(network_data)
    regions = analyze_regions(analyzed).set_index("region")

    assert regions.loc["North", "tower_count"] == 2
    assert regions.loc["South", "tower_count"] == 1


def test_regional_health_distribution(
    network_data: pd.DataFrame,
) -> None:
    analyzed = analyze_network_observations(network_data)
    regions = analyze_regions(analyzed).set_index("region")

    north = regions.loc["North"]

    assert north["healthy_observations"] == 1
    assert north["degraded_observations"] == 1
    assert north["critical_observations"] == 1

    south = regions.loc["South"]

    assert south["healthy_observations"] == 1
    assert south["degraded_observations"] == 0
    assert south["critical_observations"] == 0


def test_regional_performance_metrics(
    network_data: pd.DataFrame,
) -> None:
    analyzed = analyze_network_observations(network_data)
    regions = analyze_regions(analyzed).set_index("region")

    north = regions.loc["North"]

    assert north["avg_latency_ms"] == pytest.approx(
        (45 + 120 + 80) / 3
    )
    assert north["avg_packet_loss_pct"] == pytest.approx(
        (0.5 + 4.0 + 1.5) / 3
    )
    assert north["avg_download_speed_mbps"] == pytest.approx(
        (85 + 30 + 55) / 3
    )
    assert north["total_outage_minutes"] == 12