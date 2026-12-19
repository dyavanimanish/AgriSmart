import pandas as pd
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
import os

DATA_PATH = "uploads/Crop_recommendation.csv"
MODEL_DIR = "data/models"

os.makedirs(MODEL_DIR, exist_ok=True)

def train():
    df = pd.read_csv(DATA_PATH)
    print("Dataset shape:", df.shape)
    print("Crop distribution:\n", df['label'].value_counts())

    X = df.drop("label", axis=1)
    y = df["label"]

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    X_train, X_test, y_train, y_test = train_test_split(
        X_scaled, y, test_size=0.2, random_state=42, stratify=y  # added stratify
    )

    model = RandomForestClassifier(
        n_estimators=200,
        random_state=42,
        n_jobs=-1
    )
    model.fit(X_train, y_train)

    accuracy = model.score(X_test, y_test)
    print(f"Model Test Accuracy: {accuracy:.4f}")

    joblib.dump(model, os.path.join(MODEL_DIR, "crop_model.pkl"))
    joblib.dump(scaler, os.path.join(MODEL_DIR, "scaler.pkl"))

    print("Model & scaler saved successfully.")

if __name__ == "__main__":
    train()