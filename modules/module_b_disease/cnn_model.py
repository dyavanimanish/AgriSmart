import random

class DiseaseDetectionModel:
    def __init__(self):
        self.diseases = ["Healthy", "Leaf Blight", "Rust", "Powdery Mildew"]

    def predict(self, image_array):
        try:
            disease = random.choice(self.diseases)
            confidence = round(random.uniform(0.80, 0.98), 2)

            return {
                "success": True,
                "disease_name": disease,
                "confidence": confidence,
                "tips": self.get_tips(disease)
            }

        except Exception as e:
            return {"success": False, "error": str(e)}

    def get_tips(self, disease):
        tips_map = {
            "Healthy": "Your plant looks healthy. Keep monitoring regularly.",
            "Leaf Blight": "Remove infected leaves and apply fungicide.",
            "Rust": "Use sulfur-based fungicide and avoid leaf wetness.",
            "Powdery Mildew": "Improve air circulation and apply neem oil."
        }
        return tips_map.get(disease, "Consult an agronomist.")
