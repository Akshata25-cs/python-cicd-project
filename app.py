
from flask import Flask, jsonify
import os
from datetime import datetime

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to my CI/CD Pipeline Project!",
        "status": "Application Running Successfully",
        "project": "Automated CI/CD using Google Cloud Build",
        "developer": "DevOps Engineer",
        "timestamp": datetime.now().isoformat()
    })

@app.route("/health")
def health():
    return jsonify({
        "status": "Healthy",
        "message": "Application is working properly"
    })

@app.route("/about")
def about():
    return jsonify({
        "application": "Python Flask Application",
        "purpose": "CI/CD Pipeline Practice",
        "deployment": "Google Cloud"
    })

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)
