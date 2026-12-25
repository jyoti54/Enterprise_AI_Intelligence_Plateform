from pathlib import Path
from typing import Any

import structlog

from telecom_ai.agents.state import TelecomState
from telecom_ai.data.network_preprocessing import load_network_data
from telecom_ai.services.network_analysis import (
    analyze_network_observations,
    analyze_regions,
    analyze_towers,
)

logger = structlog.get_logger()


async def network_analysis_node(
    state: TelecomState,
) -> dict[str, Any]:
    """Analyze network performance using deterministic services."""

    region = state["region"]

    dataset_path = (
        Path(__file__).resolve().parents[3]
        / "data"
        / "raw"
        / "network"
        / "network_performance.csv"
    )

    network_df = load_network_data(dataset_path)

    # Apply regional filtering when requested.
    if region is not None:
        network_df = network_df.loc[
            network_df["region"].str.casefold()
            == region.strip().casefold()
        ].copy()

    if network_df.empty:
        logger.warning(
            "network_analysis_no_records",
            region=region,
        )

        return {
            "analysis_results": [
                f"No network records found for region: {region}."
            ],
            "evidence": [
                "No matching observations were available "
                "in the network dataset."
            ],
            "status": "failed",
        }

    # Execute deterministic network analysis.
    analyzed_df = analyze_network_observations(network_df)
    tower_summary = analyze_towers(analyzed_df)
    region_summary = analyze_regions(analyzed_df)

    total_observations = len(analyzed_df)
    total_towers = len(tower_summary)
    total_regions = len(region_summary)

    healthy_count = int(
        (analyzed_df["health_status"] == "healthy").sum()
    )
    degraded_count = int(
        (analyzed_df["health_status"] == "degraded").sum()
    )
    critical_count = int(
        (analyzed_df["health_status"] == "critical").sum()
    )

    critical_towers = tower_summary.loc[
        tower_summary["tower_health"] == "critical",
        "tower_id",
    ].tolist()

    degraded_towers = tower_summary.loc[
        tower_summary["tower_health"] == "degraded",
        "tower_id",
    ].tolist()

    highest_latency_region = region_summary.loc[
        region_summary["avg_latency_ms"].idxmax()
    ]

    highest_outage_region = region_summary.loc[
        region_summary["total_outage_minutes"].idxmax()
    ]

    total_outage_minutes = int(
        analyzed_df["outage_minutes"].sum()
    )

    scope = region if region is not None else "all regions"

    logger.info(
        "network_analysis_completed",
        region=scope,
        total_observations=total_observations,
        total_towers=total_towers,
        critical_observations=critical_count,
        critical_towers=len(critical_towers),
    )

    return {
        "analysis_results": [
            (
                f"Analyzed {total_observations} network "
                f"observations across {total_towers} towers "
                f"and {total_regions} regions for {scope}."
            ),
            (
                f"Health distribution: {healthy_count} healthy, "
                f"{degraded_count} degraded, "
                f"{critical_count} critical observations."
            ),
            (
                f"Critical towers: "
                f"{', '.join(critical_towers) or 'None'}."
            ),
            (
                f"Degraded towers: "
                f"{', '.join(degraded_towers) or 'None'}."
            ),
            (
                f"Total recorded outage duration: "
                f"{total_outage_minutes} minutes."
            ),
        ],
        "evidence": [
            "Source: Synthetic telecom network performance dataset.",
            (
                "Method: Deterministic metric thresholds "
                "with worst-observation tower classification."
            ),
            (
                f"Highest average latency: "
                f"{highest_latency_region['region']} "
                f"({highest_latency_region['avg_latency_ms']:.2f} ms)."
            ),
            (
                f"Highest total outage duration: "
                f"{highest_outage_region['region']} "
                f"({highest_outage_region['total_outage_minutes']} "
                f"minutes)."
            ),
        ],
        "status": "completed",
    }