from flask import Flask, request, jsonify, render_template
import joblib
import pandas as pd

# load model.pkl
bundle = joblib.load("model.pkl")
...

app = Flask(__name__)

# -----------------------------
# Health Check
# -----------------------------
@app.route("/", methods=["GET"])
def health_check():
    return jsonify({
        "status": "AI Cybersecurity Model Running"
    })

# -----------------------------
# ✅ ADD THIS ROUTE
# -----------------------------
@app.route("/dashboard", methods=["GET"])
def dashboard():
    return render_template("index.html")

# -----------------------------
# Prediction API
# -----------------------------
@app.route("/predict", methods=["POST"])
def predict():
    ...
  