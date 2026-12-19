from PIL import Image
import numpy as np

def preprocess_image(path):
    try:
        img = Image.open(path).convert("RGB")
        img = img.resize((224, 224))
        return np.array(img) / 255.0

    except Exception as e:
        raise ValueError(f"Image preprocessing failed: {e}")
