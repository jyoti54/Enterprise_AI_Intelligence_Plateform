from telecom_ai.data.preprocessing import load_and_clean_data
from telecom_ai.ml.features import prepare_features
from telecom_ai.ml.prediction import ChurnPredictionService


def main() -> None:
    df = load_and_clean_data()
    features, _, _ = prepare_features(df)

    service = ChurnPredictionService(threshold=0.40)

    sample = features.head(10)
    results = service.predict(sample)

    print("\n========== CHURN PREDICTIONS ==========")
    print(results.to_string(index=False))


if __name__ == "__main__":
    main()