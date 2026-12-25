from unittest.mock import patch

import pandas as pd
import pytest

from telecom_ai.agents.churn import churn_analysis_node
from telecom_ai.agents.state import TelecomState


@pytest.fixture
def initial_state() -> TelecomState:
    return {
        "request": "Analyze customer churn risk across the dataset.",
        "region": None,
        "intent": "churn_analysis",
        "analysis_results": [],
        "evidence": [],
        "final_report": "",
        "status": "pending",
    }


@pytest.mark.asyncio
async def test_global_churn_analysis(
    initial_state: TelecomState,
) -> None:
    mock_predictions = pd.DataFrame(
        {"predicted_churn": [1, 0, 1, 0]}
    )

    with (
        patch(
            "telecom_ai.agents.churn.load_and_clean_data"
        ) as mock_load,
        patch(
            "telecom_ai.agents.churn.prepare_features"
        ) as mock_features,
        patch(
            "telecom_ai.agents.churn.ChurnPredictionService"
        ) as mock_service,
    ):
        mock_features.return_value = (object(), None, None)

        mock_service.return_value.threshold = 0.40
        mock_service.return_value.predict.return_value = mock_predictions

        result = await churn_analysis_node(initial_state)

        assert result["status"] == "completed"
        assert len(result["analysis_results"]) > 0
        assert len(result["evidence"]) > 0

        assert "4" in result["analysis_results"][0]
        assert "50.00%" in result["analysis_results"][1]

        mock_load.assert_called_once()
        mock_features.assert_called_once()
        mock_service.assert_called_once()
        mock_service.return_value.predict.assert_called_once()


@pytest.mark.asyncio
async def test_regional_churn_analysis_unavailable(
    initial_state: TelecomState,
) -> None:
    initial_state["request"] = (
        "Analyze customer churn risk in North."
    )
    initial_state["region"] = "North"

    with (
        patch(
            "telecom_ai.agents.churn.load_and_clean_data"
        ) as mock_load,
        patch(
            "telecom_ai.agents.churn.prepare_features"
        ) as mock_features,
        patch(
            "telecom_ai.agents.churn.ChurnPredictionService"
        ) as mock_service,
    ):
        result = await churn_analysis_node(initial_state)

        assert result["status"] == "failed"
        assert "North" in result["analysis_results"][0]
        assert len(result["evidence"]) > 0

        mock_load.assert_not_called()
        mock_features.assert_not_called()
        mock_service.assert_not_called()