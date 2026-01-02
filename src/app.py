from flask import Flask, render_template, request, jsonify
import pandas as pd
import joblib
from pathlib import Path

# Flask app
app = Flask(__name__)

# Load model
MODEL_PATH = Path(__file__).resolve().parents[1] / "artifacts" / "heart_failure_model.joblib"
model = joblib.load(MODEL_PATH)

FEATURES = [
    "anaemia", "creatinine_phosphokinase", "diabetes", "ejection_fraction",
    "high_blood_pressure", "platelets", "serum_creatinine", "serum_sodium",
    "sex", "smoking", "time", "age_bucket"
]

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    form_values = {f: "" for f in FEATURES}

    if request.method == "POST":
        action = request.form.get("action", "predict")

        if action == "clear":
            return render_template(
                "index.html",
                features=FEATURES,
                result=None,
                values=form_values
            )

        data = {}
        for f in FEATURES:
            val = request.form.get(f, "")
            form_values[f] = val
            data[f] = float(val)

        X = pd.DataFrame([data], columns=FEATURES)
        prob = model.predict_proba(X)[0][1]
        pred = 1 if prob >= 0.5 else 0

        result = {
            "prediction": "HIGH RISK" if pred else "LOW RISK",
            "probability": round(prob * 100, 2)
        }

    return render_template(
        "index.html",
        features=FEATURES,
        result=result,
        values=form_values
    )

@app.route("/api/predict", methods=["POST"])
def api_predict():
    payload = request.get_json(force=True)
    threshold = float(payload.get("threshold", 0.5))
    features = payload.get("features", {})

    data = {f: float(features[f]) for f in FEATURES}
    X = pd.DataFrame([data], columns=FEATURES)

    prob = float(model.predict_proba(X)[0][1])
    pred = "HIGH RISK" if prob >= threshold else "LOW RISK"

    return jsonify({
        "probability": round(prob * 100, 2),
        "threshold": round(threshold * 100, 2),
        "prediction": pred
    })

if __name__ == "__main__":
    print("ROUTES:", app.url_map)  # <-- DEBUG LINE
    app.run(host="127.0.0.1", port=5000, debug=True)