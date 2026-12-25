import pandas as pd

from telecom_ai.services.network_health import (
    SEVERITY_ORDER,
    classify_network_health,
)


def analyze_network_observations(
    network_df: pd.DataFrame,
) -> pd.DataFrame:
    analyzed_df = network_df.copy()

    analyzed_df["health_status"] = analyzed_df.apply(
        lambda row: classify_network_health(
            latency_ms=row["latency_ms"],
            packet_loss_pct=row["packet_loss_pct"],
            download_speed_mbps=row["download_speed_mbps"],
            outage_minutes=row["outage_minutes"],
        ),
        axis=1,
    )

    return analyzed_df

def analyze_towers(
    analyzed_df: pd.DataFrame,
) -> pd.DataFrame:
    tower_summary = (
        analyzed_df.groupby(
            ["region", "tower_id"],
            as_index=False,
        )
        .agg(
            avg_latency_ms=("latency_ms", "mean"),
            avg_packet_loss_pct=("packet_loss_pct", "mean"),
            avg_download_speed_mbps=(
                "download_speed_mbps", "mean"
            ),
            total_outage_minutes=("outage_minutes", "sum"),
            observation_count=("health_status", "count"),
            tower_health=(
                "health_status",
                lambda statuses: max(
                    statuses,
                    key=lambda status: SEVERITY_ORDER[status],
                ),
            ),
        )
    )

    return tower_summary

def analyze_regions(
    analyzed_df: pd.DataFrame,
) -> pd.DataFrame:
    region_summary = (
        analyzed_df.groupby("region", as_index=False)
        .agg(
            tower_count=("tower_id", "nunique"),
            avg_latency_ms=("latency_ms", "mean"),
            avg_packet_loss_pct=("packet_loss_pct", "mean"),
            avg_download_speed_mbps=(
                "download_speed_mbps", "mean"
            ),
            total_outage_minutes=("outage_minutes", "sum"),
            healthy_observations=(
                "health_status",
                lambda s: (s == "healthy").sum(),
            ),
            degraded_observations=(
                "health_status",
                lambda s: (s == "degraded").sum(),
            ),
            critical_observations=(
                "health_status",
                lambda s: (s == "critical").sum(),
            ),
        )
    )

    return region_summary