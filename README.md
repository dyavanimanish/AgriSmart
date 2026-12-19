# 🌾 AgriSmart

<<<<<<< HEAD
Link: https://agrismart.onrender.com/
=======
🔗 **Live demo:** https://agrismart.onrender.com/
>>>>>>> 1fa9a68 (Resolve merge conflicts and fix deployment files)

AgriSmart is a Flask web app that gives farmers three quick decision-support tools in one place: a crop recommender, a plant disease detector and a crop price forecaster.

> **Status:** academic / demo project. The crop recommender uses a trained model. The disease detector and price forecaster are simulated, as described under [Modules](#modules) and [Known limitations](#known-limitations).

---

## Features

| Module | Route | What it does | Status |
|---|---|---|---|
| **Crop Advisor** | `/crop-advisor` | Recommends the best crop from soil nutrients (N, P, K), pH, temperature, humidity and rainfall | Trained Random Forest model |
| **Disease Detector** | `/disease-detector` | Upload a leaf photo and get a disease label, a confidence score and treatment tips | Placeholder (random output) |
| **Price Forecaster** | `/price-forecaster` | Shows the current price in INR/kg and a 7-day outlook for a crop | Live price via API Ninjas plus simulated trend |

## Tech stack

- **Backend:** Python 3.11+, Flask, Gunicorn
- **ML:** scikit-learn (Random Forest and StandardScaler), NumPy, pandas, joblib
- **Image handling:** Pillow
- **Frontend:** Jinja2 templates, vanilla JavaScript, CSS
- **External API:** [API Ninjas Commodity Price](https://api-ninjas.com/api/commodityprice)

## Architecture

### System overview

```mermaid
flowchart TD
    U([👨‍🌾 User / Browser]) --> UI

    subgraph FE["Frontend · Jinja2 templates + static JS/CSS"]
        UI["base.html · index.html"]
        P1["crop_advisor.html"]
        P2["disease_detector.html"]
        P3["price_forecaster.html"]
        UI --> P1 & P2 & P3
    end

    P1 -- "POST JSON" --> A1
    P2 -- "POST image (multipart)" --> A2
    P3 -- "POST JSON" --> A3

    subgraph BE["Backend · Flask app (app.py) served by Gunicorn"]
        A1["/api/recommend-crop"]
        A2["/api/detect-disease"]
        A3["/api/forecast-price"]
    end

    A1 --> PP1["preprocess_soil_data()<br/>7 numeric features"]
    A2 --> PP2["preprocess_image()<br/>RGB · 224×224 · normalise"]
    A3 --> M3

    subgraph ML["Modules"]
        M1["Module A · CropRecommendationModel<br/>Random Forest + StandardScaler"]
        M2["Module B · DiseaseDetectionModel<br/>placeholder (random output)"]
        M3["Module C · PricePredictionModel"]
    end

    PP1 --> M1
    PP2 --> M2

    M1 -.loads.-> PKL[("data/models<br/>crop_model.pkl · scaler.pkl")]
    M3 <-->|"HTTPS · API key"| EXT["API Ninjas<br/>Commodity Price API"]
    M3 -.on failure.-> FB["Fallback sample<br/>mandi rates"]

    M1 --> R["JSON response"]
    M2 --> R
    M3 --> R
    R --> U
```

### Request flow: crop recommendation

```mermaid
sequenceDiagram
    actor F as Farmer
    participant B as Browser
    participant S as Flask (app.py)
    participant P as preprocess_soil_data
    participant M as Random Forest model

    F->>B: Enter N, P, K, pH, temp, humidity, rainfall
    B->>S: POST /api/recommend-crop (JSON)
    S->>P: raw input
    P-->>S: [N, P, K, temp, humidity, pH, rainfall]
    S->>M: predict(features)
    M->>M: scale, predict, take max probability
    M-->>S: crop_name + confidence
    S-->>B: JSON response
    B-->>F: Recommended crop card
```

### Request flow: disease detection

```mermaid
flowchart LR
    A[Upload leaf image] --> B{PNG / JPG / JPEG<br/>and ≤ 5 MB?}
    B -- No --> E[400 error JSON]
    B -- Yes --> C[Save temporarily<br/>to UPLOAD_FOLDER]
    C --> D[preprocess_image<br/>224×224 RGB array]
    D --> F[DiseaseDetectionModel.predict]
    F --> G[Delete temp file]
    G --> H[JSON: disease, confidence, tips]
```

## Project structure

```
AgriSmart/
├── app.py                      # Flask app: pages and JSON APIs
├── config.py                   # Config class (reads env vars)
├── requirements.txt
├── Procfile                    # Gunicorn start command (Heroku/Railway style hosts)
├── render.yaml                 # One-click Render blueprint
├── .env.example                # Environment variable template
├── data/models/
│   ├── crop_model.pkl          # Trained Random Forest
│   └── scaler.pkl              # Fitted StandardScaler
├── modules/
│   ├── module_a_crop/          # Crop model wrapper and training script
│   ├── module_b_disease/       # Disease detection (placeholder)
│   └── module_c_price/         # Price lookup and forecast
├── preprocessing/              # Soil-data and image preprocessing
├── templates/                  # HTML pages
├── static/                     # CSS and JS
└── uploads/
    └── Crop_recommendation.csv # Training dataset
```

## Getting started

### Prerequisites

- Python 3.11 or newer
- `pip`
- (Optional) a free [API Ninjas](https://api-ninjas.com/) key for live prices

### Run locally

```bash
# 1. Clone
git clone https://github.com/dyavanimanish/AgriSmart.git
cd AgriSmart

# 2. Create a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. (Optional) set environment variables
cp .env.example .env            # then export them, see below

# 5. Start the dev server
FLASK_DEBUG=1 python app.py
```

Open <http://localhost:5000>.

### Environment variables

| Variable | Required | Default | Purpose |
|---|---|---|---|
| `SECRET_KEY` | Recommended in production | `dev-only-change-me` | Flask session signing key |
| `API_NINJAS_KEY` | No | *(empty)* | Enables live commodity prices. Without it the app uses sample mandi rates. |
| `UPLOAD_FOLDER` | No | `/tmp/uploads` | Temporary folder for uploaded leaf images |
| `FLASK_DEBUG` | No | off | Set to `1` for debug mode (local only) |
| `PORT` | No | `5000` | Port the server listens on |

> Never commit real keys. Keep them in environment variables or a local `.env` file, which is git-ignored.

## API reference

All endpoints return JSON with a `success` field.

### `POST /api/recommend-crop`

```json
{
  "nitrogen": 90, "phosphorus": 42, "potassium": 43,
  "temperature": 21, "humidity": 82, "ph": 6.5, "rainfall": 203
}
```

Response:

```json
{ "success": true, "crop_name": "rice", "confidence": 0.94 }
```

### `POST /api/detect-disease`

`multipart/form-data` with an `image` field (PNG, JPG or JPEG, max 5 MB).

```json
{
  "success": true,
  "disease_name": "Healthy",
  "confidence": 0.81,
  "tips": "Your plant looks healthy. Keep monitoring regularly."
}
```

### `POST /api/forecast-price`

```json
{ "crop_name": "wheat" }
```

Response (abridged):

```json
{
  "success": true,
  "crop_name": "Wheat",
  "current_price_kg": 25.0,
  "currency": "INR",
  "unit": "per kg",
  "prices_7days": [25.26, 23.38, 28.34, 28.24, 23.11, 25.42, 27.27],
  "statistics": { "min": 23.11, "max": 28.34, "avg": 25.86 },
  "source": "Demo / Approximate mandi rates"
}
```

## Modules

### A. Crop recommendation

A Random Forest classifier (200 trees) trained on the [Crop Recommendation dataset](uploads/Crop_recommendation.csv). The dataset has 2,200 rows and 22 crops, and its features are N, P, K, temperature, humidity, pH and rainfall. Inputs are standardised with a `StandardScaler` before prediction.

To retrain (this overwrites the files in `data/models/`):

```bash
python -m modules.module_a_crop.train_random_forest
```

The saved model was created with **scikit-learn 1.8.0**, so `requirements.txt` pins that version. Retrain the model if you change it.

### B. Disease detection

The upload, validation and preprocessing flow (RGB, 224×224, normalised) is in place. The prediction step in `modules/module_b_disease/cnn_model.py` is a **placeholder that returns a random label**. To make it real, train a CNN, for example on [PlantVillage](https://www.kaggle.com/datasets/emmarex/plantdisease), save it, and load it in `DiseaseDetectionModel.predict()`.

### C. Price forecasting

Fetches the current commodity price from API Ninjas, converts USD per bushel to INR per kg, and shows a 7-day outlook. The 7-day values are **randomly generated around the current price**. They are not a statistical forecast. If no API key is set or the API fails, sample rates are used.

## Deployment

### Render (free tier)

1. Push this repo to GitHub.
2. In Render, choose **New → Blueprint** and select the repo. `render.yaml` is picked up automatically.
3. Enter `API_NINJAS_KEY` when prompted. `SECRET_KEY` is generated for you.
4. Deploy. Free services sleep after about 15 minutes idle, so the first request after a pause is slow.

### Any Procfile host (Railway, Heroku, etc.)

```
web: gunicorn app:app --bind 0.0.0.0:$PORT --workers 2 --timeout 120
```

Set `SECRET_KEY` and `API_NINJAS_KEY` in the host's environment settings.

## Known limitations

- Disease detection output is random. Do not use it for real agronomic decisions.
- The price "forecast" is simulated noise around a live price, not a prediction model.
- Crop recommendations come from a public dataset. Treat them as guidance and confirm with a local agronomist or soil test.
- Uploaded images are stored only temporarily and are deleted after each request.

## Roadmap

- [ ] Train and integrate a real CNN for plant disease detection
- [ ] Replace the simulated price trend with a time-series model (e.g. ARIMA)
- [ ] Use Indian mandi price data (e.g. Agmarknet) instead of converted global prices
- [ ] Add multilingual support
- [ ] Add unit tests and CI

## Contributing

Issues and pull requests are welcome. Please open an issue first to discuss larger changes.

## License

This project is licensed under the [MIT License](LICENSE).
