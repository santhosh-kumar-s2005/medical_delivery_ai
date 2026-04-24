import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report

# -----------------------------
# LOAD DATASET
# -----------------------------
df = pd.read_csv("data/priority_dataset.csv")

print("Dataset loaded")
print(df.head())
print(df.columns)

# -----------------------------
# FEATURES & TARGET
# -----------------------------
X = df[
    [
        "Package_Type",
        "Product",
        "Essentiality_Level",
        "Deadline_hrs",
        "Distance_km"
    ]
]

y = df["Priority_Class"]


# -----------------------------
# PREPROCESSING
# -----------------------------
categorical_features = [
    "Package_Type",
    "Product",
    "Essentiality_Level"
]

numeric_features = [
    "Deadline_hrs",
    "Distance_km"
]


preprocessor = ColumnTransformer(
    transformers=[
        ("cat", OneHotEncoder(handle_unknown="ignore"), categorical_features),
        ("num", "passthrough", numeric_features)
    ]
)

# -----------------------------
# MODEL
# -----------------------------
model = Pipeline(
    steps=[
        ("preprocessor", preprocessor),
        ("classifier", RandomForestClassifier(
            n_estimators=200,
            class_weight="balanced",
            random_state=42
        ))
    ]
)

# -----------------------------
# TRAIN / TEST SPLIT
# -----------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    stratify=y,
    random_state=42
)

# -----------------------------
# TRAIN MODEL
# -----------------------------
model.fit(X_train, y_train)

# -----------------------------
# EVALUATION
# -----------------------------
y_pred = model.predict(X_test)
print("\n=== CLASSIFICATION REPORT ===")
print(classification_report(y_test, y_pred))

# -----------------------------
# SAVE MODEL
# -----------------------------
joblib.dump(model, "model/priority_model.pkl")

print("\n✅ Model trained and saved as priority_model.pkl")
