from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to my DevOps journey",
        "developer": "Asif Siddiqui",
        "day": 12,
        "technology": "Docker and Flask"
    })


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy"
    }), 200
