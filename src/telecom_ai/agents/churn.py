from typing import Any

import structlog

from telecom_ai.agents.state import TelecomState
from telecom_ai.data.preprocessing import load_and_clean_data
from telecom_ai.ml.features import prepare_features
from telecom_ai.ml.prediction import ChurnPredictionService

logger = structlog.get_logger()


async def churn_analysis_node(
    state: TelecomState,
) -> dict[str, Any]:
    """Analyze churn risk using the trained ML pipeline."""

    region = state["region"]

    if region is not None:
        logger.warning(
            "regional_churn_analysis_unavailable",
            region=region,
        )

        return {
            "analysis_results": [
                (
                    f"Regional churn analysis for {region} cannot be "
                    "performed because the current dataset does not "
                    "contain regional information."
                ),
            ],
            "evidence": [
                (
                    "The IBM Telco Customer Churn benchmark does not "
                    "contain a region column."
                ),
            ],
            "status": "failed",
        }

    df = load_and_clean_data()
    features, _, _ = prepare_features(df)

    service = ChurnPredictionService()
    predictions = service.predict(features)

    total_customers = len(predictions)
    flagged_customers = int(predictions["predicted_churn"].sum())

    flagged_percentage = (
        flagged_customers / total_customers * 100
        if total_customers
        else 0.0
    )

    logger.info(
        "churn_analysis_completed",
        total_customers=total_customers,
        flagged_customers=flagged_customers,
        threshold=service.threshold,
    )

    return {
        "analysis_results": [
            f"Scored {total_customers} benchmark customer records.",
            (
                f"{flagged_customers} customers "
                f"({flagged_percentage:.2f}%) were flagged "
                f"for churn risk at threshold {service.threshold:.2f}."
            ),
        ],
        "evidence": [
            "Source: IBM Telco Customer Churn benchmark dataset.",
            "Method: Saved Logistic Regression pipeline.",
            (
                "Scores include training records and are not "
                "an independent model evaluation."
            ),
        ],
        "status": "completed",
    }