from pathlib import Path

from telecom_ai.data.network_preprocessing import load_network_data
from telecom_ai.services.network_analysis import (
    analyze_network_observations,
    analyze_regions,
    analyze_towers,
)


def main() -> None:
    dataset_path = (
        Path(__file__).resolve().parents[1]
        / "data"
        / "raw"
        / "network"
        / "network_performance.csv"
    )

    # Load and preprocess network data
    network_df = load_network_data(dataset_path)

    # Classify individual network observations
    analyzed_df = analyze_network_observations(network_df)

    # Aggregate results by tower and region
    tower_summary = analyze_towers(analyzed_df)
    region_summary = analyze_regions(analyzed_df)

    print("\n========== OBSERVATION HEALTH ==========")
    print(
        analyzed_df[
            ["region", "tower_id", "health_status"]
        ].to_string(index=False)
    )

    print("\n========== TOWER SUMMARY ==========")
    print(tower_summary.to_string(index=False))

    print("\n========== REGIONAL SUMMARY ==========")
    print(region_summary.to_string(index=False))

    print("\n========== HEALTH DISTRIBUTION ==========")
    print(analyzed_df["health_status"].value_counts())

    print("\n========== DATASET OVERVIEW ==========")
    print(f"Total observations: {len(analyzed_df)}")
    print(f"Total towers: {analyzed_df['tower_id'].nunique()}")
    print(f"Total regions: {analyzed_df['region'].nunique()}")

    print("\nNetwork analysis completed successfully.")


if __name__ == "__main__":
    main()