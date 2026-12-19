from flask import Flask, render_template, request, jsonify
from werkzeug.utils import secure_filename
import os

from modules.module_a_crop.random_forest_model import CropRecommendationModel
from modules.module_b_disease.cnn_model import DiseaseDetectionModel
from modules.module_c_price.price_prediction import PricePredictionModel

from preprocessing.data_preprocessing import preprocess_soil_data
from preprocessing.image_preprocessing import preprocess_image

from datetime import datetime
<<<<<<< HEAD

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-only-change-me')
app.config['UPLOAD_FOLDER'] = os.environ.get('UPLOAD_FOLDER', '/tmp/uploads')
=======
from flask import Flask

# Add this helper function
def datetimeformat(value, format='%Y'):
    if value == 'now':
        value = datetime.now()
    return value.strftime(format)

app = Flask(__name__)
# ... rest of your code ...

# Register the filter
app.jinja_env.filters['datetime'] = datetimeformat

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
>>>>>>> 7ee6764fc9bbb429936f85749bf37cba9a69c22c
app.config['ALLOWED_EXTENSIONS'] = {'png', 'jpg', 'jpeg'}
app.config['MAX_CONTENT_LENGTH'] = 5 * 1024 * 1024  # 5MB limit

os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

crop_model = CropRecommendationModel()
disease_model = DiseaseDetectionModel()
price_model = PricePredictionModel()

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

# ------------------ ROUTES ------------------


@app.context_processor
def utility_processor():
    return dict(
        current_year=datetime.now().year
    )


@app.route('/')
def index():
    return render_template('index.html')

@app.route('/crop-advisor')
def crop_advisor():
    return render_template('crop_advisor.html')

@app.route('/disease-detector')
def disease_detector():
    return render_template('disease_detector.html')

@app.route('/price-forecaster')
def price_forecaster():
    return render_template('price_forecaster.html')

# ------------------ APIs ------------------

@app.route('/api/recommend-crop', methods=['POST'])
def recommend_crop():
    try:
        data = request.get_json()
        print("Received crop request data:", data)          # ← debug

        features = preprocess_soil_data(data)
        print("Processed features:", features)              # ← debug

        prediction = crop_model.predict(features)
        print("Prediction result:", prediction)             # ← debug

        return jsonify(prediction)

    except Exception as e:
        print("Crop recommendation error:", str(e))         # ← debug
        return jsonify({"success": False, "error": str(e)}), 400

@app.route('/api/detect-disease', methods=['POST'])
def detect_disease():
    try:
        if 'image' not in request.files:
            return jsonify({"success": False, "error": "No file uploaded"}), 400

        file = request.files['image']

        if file.filename == '':
            return jsonify({"success": False, "error": "Empty filename"}), 400

        if not allowed_file(file.filename):
            return jsonify({"success": False, "error": "Invalid file type"}), 400

        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)

        processed = preprocess_image(filepath)
        prediction = disease_model.predict(processed)

        os.remove(filepath)

        return jsonify(prediction)

    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500


@app.route('/api/forecast-price', methods=['POST'])
def forecast_price():
    try:
        crop = request.get_json().get('crop_name')

        if not crop:
            return jsonify({"success": False, "error": "Crop name required"}), 400

        prediction = price_model.predict(crop)
        return jsonify(prediction)

    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 400


if __name__ == '__main__':
<<<<<<< HEAD
    app.run(debug=os.environ.get('FLASK_DEBUG') == '1',
            host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
=======
    app.run(debug=True)
>>>>>>> 7ee6764fc9bbb429936f85749bf37cba9a69c22c
