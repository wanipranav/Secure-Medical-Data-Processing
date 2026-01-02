import pandas as pd
import joblib
import matplotlib.pyplot as plt
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay, classification_report

from config import PROCESSED_CSV, ARTIFACTS_DIR


def main():
    # Load model
    model_path = ARTIFACTS_DIR / "heart_failure_model.joblib"
    model = joblib.load(model_path)

    # Load masked data
    df = pd.read_csv(PROCESSED_CSV)
    X = df.drop("DEATH_EVENT", axis=1)
    y = df["DEATH_EVENT"]

    # Predict
    y_pred = model.predict(X)

    # Confusion Matrix
    cm = confusion_matrix(y, y_pred)
    disp = ConfusionMatrixDisplay(
        confusion_matrix=cm,
        display_labels=["Survived", "Death"]
    )

    disp.plot(cmap="Blues")
    plt.title("Heart Failure Prediction — Privacy Preserved")
    plt.show()

    # Classification Report
    print("\nClassification Report (Privacy-Preserving Evaluation):\n")
    print(classification_report(y, y_pred))


if __name__ == "__main__":
    main()
