from unittest.mock import Mock

import pandas as pd
import pytest
from sklearn.pipeline import Pipeline

from telecom_ai.ml.prediction import ChurnPredictionService


def test_prediction_threshold() -> None:
    model = Mock(spec=Pipeline)
    model.predict_proba.return_value = pd.DataFrame(
        [[0.80, 0.20], [0.60, 0.40], [0.20, 0.80]]
    ).to_numpy()

    service = ChurnPredictionService(model=model, threshold=0.40)
    features = pd.DataFrame({"tenure": [12, 24, 36]})

    result = service.predict(features)

    assert result["churn_probability"].tolist() == [0.20, 0.40, 0.80]
    assert result["predicted_churn"].tolist() == [0, 1, 1]


@pytest.mark.parametrize("threshold", [-0.1, 1.1])
def test_invalid_threshold(threshold: float) -> None:
    model = Mock(spec=Pipeline)

    with pytest.raises(ValueError, match="Threshold"):
        ChurnPredictionService(model=model, threshold=threshold)