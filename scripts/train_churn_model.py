
from sklearn.metrics import (
    accuracy_score,
    average_precision_score,
    classification_report,
    confusion_matrix,
    precision_recall_fscore_support,
    roc_auc_score,
)
from sklearn.model_selection import train_test_split

from telecom_ai.data.preprocessing import load_and_clean_data
from telecom_ai.ml.artifacts import save_model
from telecom_ai.ml.features import prepare_features
from telecom_ai.ml.model import build_churn_model


def main() -> None:
    # 1. Load and clean the dataset.
    df = load_and_clean_data()

    # 2. Separate features and target.
    X, y, preprocessor = prepare_features(df)

    # 3. Split data while preserving churn distribution.
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y,
    )

    # 4. Build the complete ML pipeline.
    model = build_churn_model(preprocessor)

    # 5. Train the model.
    model.fit(X_train, y_train)

    # 6. Generate predictions.
    y_pred = model.predict(X_test)
    y_prob = model.predict_proba(X_test)[:, 1]

    # 7. Evaluate model performance.
    print("\n========== DATA SPLIT ==========")
    print(f"Training records: {len(X_train)}")
    print(f"Testing records: {len(X_test)}")

    print("\n========== MODEL PERFORMANCE ==========")
    print(f"Accuracy: {accuracy_score(y_test, y_pred):.4f}")
    print(f"ROC-AUC: {roc_auc_score(y_test, y_prob):.4f}")
    print(
        "PR-AUC: "
        f"{average_precision_score(y_test, y_prob):.4f}"
    )

    print("\n========== CLASSIFICATION REPORT ==========")
    print(
        classification_report(
            y_test,
            y_pred,
            target_names=["No Churn", "Churn"],
            zero_division=0,
        )
    )

    print("\n========== CONFUSION MATRIX ==========")
    print(confusion_matrix(y_test, y_pred))

    
    
    print("\n========== THRESHOLD ANALYSIS ==========")

    thresholds = [0.30, 0.40, 0.50, 0.60, 0.70]

    print(
        f"{'Threshold':<12}"
        f"{'Precision':<12}"
        f"{'Recall':<12}"
        f"{'F1-score':<12}"
        f"{'False Pos':<12}"
        f"{'False Neg':<12}"
    )

    for threshold in thresholds:
        threshold_predictions = (y_prob >= threshold).astype(int)

        precision, recall, f1, _ = precision_recall_fscore_support(
            y_test,
            threshold_predictions,
            average="binary",
            zero_division=0,
        )

        _tn, fp, fn, _tp = confusion_matrix(
            y_test,
            threshold_predictions,
            labels=[0, 1],
        ).ravel()

        print(
            f"{threshold:<12.2f}"
            f"{precision:<12.4f}"
            f"{recall:<12.4f}"
            f"{f1:<12.4f}"
            f"{fp:<12}"
            f"{fn:<12}"
        )
        
    save_model(model)

    print("\n========== MODEL ARTIFACT ==========")
    print("Model saved successfully.")

if __name__ == "__main__":
    main()
