
import os
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "Deplexo Flask test is running!"

@app.route("/health")
def health():
    return jsonify(status="ok", service="flask-test")

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 3000))
    app.run(host="0.0.0.0", port=port)
