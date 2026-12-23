from pathlib import Path

import joblib
from sklearn.pipeline import Pipeline

MODEL_PATH = Path("artifacts/churn_model.joblib")


def save_model(model: Pipeline) -> None:
    """Save the trained churn prediction pipeline."""

    MODEL_PATH.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    joblib.dump(model, MODEL_PATH)


def load_model() -> Pipeline:
    """Load the trained churn prediction pipeline."""

    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            f"Model artifact not found: {MODEL_PATH}"
        )

    return joblib.load(MODEL_PATH)