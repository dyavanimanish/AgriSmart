import joblib
import numpy as np
import os

class CropRecommendationModel:
    def __init__(self, model_path='data/models/crop_model.pkl',
                 scaler_path='data/models/scaler.pkl'):
        try:
            if not os.path.exists(model_path):
                raise FileNotFoundError(f"Model not found: {model_path}")
            if not os.path.exists(scaler_path):
                raise FileNotFoundError(f"Scaler not found: {scaler_path}")

            self.model = joblib.load(model_path)
            self.scaler = joblib.load(scaler_path)

        except Exception as e:
            print(f"[Crop Model Error] {e}")
            self.model = None
            self.scaler = None

    def predict(self, features):
        if self.model is None or self.scaler is None:
            return {"success": False, "error": "Model not loaded"}

        try:
            features = np.array(features).reshape(1, -1)
            scaled_features = self.scaler.transform(features)

            prediction = self.model.predict(scaled_features)[0]
            confidence = round(
                float(max(self.model.predict_proba(scaled_features)[0])),
                2
            )

            return {
                "success": True,
                "crop_name": str(prediction),
                "confidence": confidence
            }

        except Exception as e:
            return {"success": False, "error": str(e)}
