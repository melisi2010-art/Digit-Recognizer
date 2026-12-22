import base64
import binascii
from pathlib import Path

import numpy as np
from flask import Flask, jsonify, request, send_file
from flask_cors import CORS
from tensorflow.keras.models import load_model

if __package__:
    from .preprocessing import preprocess_image
else:
    from preprocessing import preprocess_image


app = Flask(__name__)
CORS(app)

PROJECT_ROOT = Path(__file__).resolve().parent.parent
MODEL_PATH = PROJECT_ROOT / "model" / "handwritten_digit_model.keras"
FRONTEND_PATH = PROJECT_ROOT / "frontend" / "index.html"

# Load the trained model once per serverless instance, not on every request.
model = load_model(MODEL_PATH, compile=False)


@app.route("/", methods=["GET"])
def home():
    """Serve the web interface from the same origin as the prediction API."""
    return send_file(FRONTEND_PATH)


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "model_loaded": model is not None})


@app.route("/predict", methods=["POST"])
def predict():
    payload = request.get_json(silent=True)
    if not isinstance(payload, dict):
        return jsonify({"error": "Request body must be a JSON object."}), 400

    image_data = payload.get("image")
    if not isinstance(image_data, str) or not image_data:
        return jsonify({"error": "No image provided. Send a base64 image in the 'image' field."}), 400

    # Accept either a raw base64 string or a data URL from canvas.toDataURL().
    if isinstance(image_data, str) and image_data.startswith("data:"):
        if "," not in image_data:
            return jsonify({"error": "Invalid image data URL."}), 400
        image_data = image_data.split(",", 1)[1]

    try:
        image_bytes = base64.b64decode(image_data, validate=True)
        model_input = preprocess_image(image_bytes)
    except (binascii.Error, OSError, ValueError) as error:
        return jsonify({"error": str(error) or "Invalid image data."}), 400

    try:
        probabilities = model.predict(model_input, verbose=0)[0]
    except Exception:
        app.logger.exception("Prediction failed")
        return jsonify({"error": "Prediction failed. Check the server logs."}), 500

    predicted_digit = int(np.argmax(probabilities))
    confidence = float(probabilities[predicted_digit])

    return jsonify({
        "predicted_digit": predicted_digit,
        "confidence": confidence,
        "probabilities": [float(value) for value in probabilities]
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
