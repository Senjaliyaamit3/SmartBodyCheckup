
import os
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# Project paths
BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

DATASET_PATH = os.path.join(
    BASE_DIR, "datasets", "heart.csv"
)

MODEL_DIR = os.path.join(BASE_DIR, "saved_models")
MODEL_PATH = os.path.join(
    MODEL_DIR, "heart_model.pkl"
)

os.makedirs(MODEL_DIR, exist_ok=True)

# Load dataset
print("Loading Heart Disease Dataset...")

df = pd.read_csv(DATASET_PATH)

# Convert columns to numeric
df = df.apply(pd.to_numeric, errors="coerce")

print("Dataset Shape:", df.shape)

# Remove rows without target
df = df.dropna(subset=["target"])

# Convert target into binary classification
df["target"] = (df["target"] > 0).astype(int)

# Features and target
X = df.drop("target", axis=1)
y = df["target"]

feature_names = list(X.columns)

print("Target Distribution:")
print(y.value_counts())

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Build ML pipeline
pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("classifier", RandomForestClassifier(
        n_estimators=200,
        random_state=42,
        class_weight="balanced"
    ))
])

# Train model
print("\nTraining Heart Disease Model...")

pipeline.fit(X_train, y_train)

# Test model
y_pred = pipeline.predict(X_test)

print("\nAccuracy:", accuracy_score(y_test, y_pred))

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

# Save model
joblib.dump(
    {
        "model": pipeline,
        "feature_names": feature_names
    },
    MODEL_PATH
)

print("\nHeart Model Saved Successfully!")
print("Saved Path:", MODEL_PATH)
