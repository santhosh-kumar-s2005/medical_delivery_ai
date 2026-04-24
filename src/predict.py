import joblib
import pandas as pd
from rules import apply_rules

# Load trained model
model = joblib.load("model/priority_model.pkl")
print("✅ Model loaded")


def predict_priority(input_data):
    df = pd.DataFrame([input_data])

    ml_class = model.predict(df)[0]
    proba = model.predict_proba(df)[0]
    confidence_score = round(max(proba) * 100, 2)

    final_class = apply_rules(input_data, ml_class, confidence_score)

    return {
        "ML_Prediction": ml_class,
        "Final_Priority": final_class,
        "Confidence_Score": confidence_score
    }
