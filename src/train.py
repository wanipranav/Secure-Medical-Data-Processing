import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score, roc_auc_score
import joblib

from config import PROCESSED_CSV, ARTIFACTS_DIR


def main():
    # Load privacy-preserved data
    df = pd.read_csv(PROCESSED_CSV)

    X = df.drop("DEATH_EVENT", axis=1)
    y = df["DEATH_EVENT"]

    # Train-test split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    # ML pipeline (scaling + model)
    pipeline = Pipeline([
        ("scaler", StandardScaler()),
        ("model", LogisticRegression(max_iter=1000))
    ])

    pipeline.fit(X_train, y_train)

    # Evaluation
    y_pred = pipeline.predict(X_test)
    y_prob = pipeline.predict_proba(X_test)[:, 1]

    acc = accuracy_score(y_test, y_pred)
    auc = roc_auc_score(y_test, y_prob)

    print(f"Accuracy: {acc:.3f}")
    print(f"ROC-AUC: {auc:.3f}")

    # Save model
    ARTIFACTS_DIR.mkdir(parents=True, exist_ok=True)
    model_path = ARTIFACTS_DIR / "heart_failure_model.joblib"
    joblib.dump(pipeline, model_path)

    print("Model saved at:", model_path)


if __name__ == "__main__":
    main()
