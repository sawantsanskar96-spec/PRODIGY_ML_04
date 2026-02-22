from flask import Flask, render_template, request, jsonify
import tensorflow as tf
import numpy as np
import cv2
import base64

app = Flask(__name__)

model = tf.keras.models.load_model("model.h5")
IMG_SIZE = 64

gesture_names = [
    "Palm", "L", "Fist", "Fist Moved", "Thumb",
    "Index", "OK", "Palm Moved", "C", "Down"
]

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.json

        if not data or "image" not in data:
            return jsonify({"error": "No image received"}), 400

        encoded_data = data["image"].split(",")[1]

        np_arr = np.frombuffer(base64.b64decode(encoded_data), np.uint8)
        img = cv2.imdecode(np_arr, cv2.IMREAD_GRAYSCALE)

        if img is None:
            return jsonify({"error": "Image decoding failed"}), 400

        img = cv2.resize(img, (IMG_SIZE, IMG_SIZE))
        img = img / 255.0
        img = img.reshape(1, IMG_SIZE, IMG_SIZE, 1)

        preds = model.predict(img)
        class_index = np.argmax(preds)
        confidence = float(np.max(preds)) * 100

        return jsonify({
            "gesture": gesture_names[class_index],
            "confidence": round(confidence, 2)
        })

    except Exception as e:
        print("Error:", e)
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)