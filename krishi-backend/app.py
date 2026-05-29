from flask import Flask, jsonify
import random

app = Flask(__name__)

@app.route("/")
def home():
    return "Krishi Raksha Backend Working ✅"

@app.route("/predict")
def predict():
    diseases = ["Healthy", "Leaf Spot", "Blight", "Powdery Mildew"]
    return jsonify({"result": random.choice(diseases)})

if __name__ == "__main__":
    app.run()