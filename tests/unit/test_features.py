
from telecom_ai.data.preprocessing import load_and_clean_data
from telecom_ai.ml.features import (
    CATEGORICAL_FEATURES,
    NUMERICAL_FEATURES,
    prepare_features,
)


def test_feature_preparation():
    df = load_and_clean_data()

    X, y, preprocessor = prepare_features(df)

    assert len(X) == 7043
    assert len(y) == 7043

    assert "customerID" not in X.columns
    assert "Churn" not in X.columns

    assert X[NUMERICAL_FEATURES].shape[1] == 3
    assert X[CATEGORICAL_FEATURES].shape[1] == 16

    assert set(y.unique()) == {0, 1}

    assert preprocessor is not None


def test_churn_target_mapping():
    df = load_and_clean_data()

    _, y, _ = prepare_features(df)

    assert y.value_counts()[0] == 5174
    assert y.value_counts()[1] == 1869
