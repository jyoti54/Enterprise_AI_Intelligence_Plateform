import pandas as pd
from sklearn.pipeline import Pipeline

from telecom_ai.ml.artifacts import load_model

DEFAULT_THRESHOLD = 0.40


class ChurnPredictionService:
    def __init__(
        self,
        model: Pipeline | None = None,
        threshold: float = DEFAULT_THRESHOLD,
    ) -> None:
        if not 0.0 <= threshold <= 1.0:
            raise ValueError("Threshold must be between 0 and 1.")

        self.model = model if model is not None else load_model()
        self.threshold = threshold

    def predict(self, features: pd.DataFrame) -> pd.DataFrame:
        """Return churn scores and predicted classes for each customer."""
        probabilities = self.model.predict_proba(features)[:, 1]

        return pd.DataFrame(
            {
                "churn_probability": probabilities,
                "predicted_churn": (
                    probabilities >= self.threshold
                ).astype(int),
            },
            index=features.index,
        )