from typing import Literal

HealthStatus = Literal["healthy", "degraded", "critical"]

SEVERITY_ORDER: dict[HealthStatus, int] = {
    "healthy": 0,
    "degraded": 1,
    "critical": 2,
}


def classify_latency(latency_ms: float) -> HealthStatus:
    if latency_ms <= 60:
        return "healthy"
    if latency_ms <= 100:
        return "degraded"
    return "critical"


def classify_packet_loss(packet_loss_pct: float) -> HealthStatus:
    if packet_loss_pct <= 1:
        return "healthy"
    if packet_loss_pct <= 3:
        return "degraded"
    return "critical"


def classify_download_speed(download_speed_mbps: float) -> HealthStatus:
    if download_speed_mbps >= 70:
        return "healthy"
    if download_speed_mbps >= 40:
        return "degraded"
    return "critical"


def classify_outage(outage_minutes: float) -> HealthStatus:
    if outage_minutes == 0:
        return "healthy"
    if outage_minutes <= 5:
        return "degraded"
    return "critical"


def classify_network_health(
    latency_ms: float,
    packet_loss_pct: float,
    download_speed_mbps: float,
    outage_minutes: float,
) -> HealthStatus:
    metric_statuses: list[HealthStatus] = [
        classify_latency(latency_ms),
        classify_packet_loss(packet_loss_pct),
        classify_download_speed(download_speed_mbps),
        classify_outage(outage_minutes),
    ]

    return max(
        metric_statuses,
        key=lambda status: SEVERITY_ORDER[status],
    )