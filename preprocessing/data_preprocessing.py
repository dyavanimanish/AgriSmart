def preprocess_soil_data(data):
    required_fields = [
        "nitrogen", "phosphorus", "potassium",
        "temperature", "humidity", "ph", "rainfall"
    ]

    try:
        return [float(data.get(field, 0)) for field in required_fields]

    except ValueError:
        raise ValueError("Invalid numeric input in soil data")
