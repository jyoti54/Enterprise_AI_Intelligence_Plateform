from telecom_ai.services.network_health import (
    classify_network_health,
)


def main() -> None:
    scenarios = [
        {
            "tower_id": "T001",
            "latency_ms": 45,
            "packet_loss_pct": 0.5,
            "download_speed_mbps": 85,
            "outage_minutes": 0,
        },
        {
            "tower_id": "T002",
            "latency_ms": 80,
            "packet_loss_pct": 1.5,
            "download_speed_mbps": 55,
            "outage_minutes": 2,
        },
        {
            "tower_id": "T003",
            "latency_ms": 120,
            "packet_loss_pct": 0.8,
            "download_speed_mbps": 75,
            "outage_minutes": 0,
        },
    ]

    print("\n========== NETWORK HEALTH CLASSIFICATION ==========")

    for scenario in scenarios:
        status = classify_network_health(
            latency_ms=scenario["latency_ms"],
            packet_loss_pct=scenario["packet_loss_pct"],
            download_speed_mbps=scenario["download_speed_mbps"],
            outage_minutes=scenario["outage_minutes"],
        )

        print(f"{scenario['tower_id']}: {status}")


if __name__ == "__main__":
    main()