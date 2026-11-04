"""
Flask backend for Fake News Detection System.

Uses the explicitly attributed GhostFaith replacement, not the lost original.
POST /predict with JSON: {"text": "..."} → {"prediction": "Real News" | "Fake News"}
"""

import os

from flask import Flask, request, jsonify, send_from_directory

from model_interface import predict, model_status

app = Flask(__name__)

try:
    from flask_cors import CORS
    CORS(app)
except ImportError:
    @app.after_request
    def add_cors_headers(response):
        response.headers["Access-Control-Allow-Origin"] = "*"
        response.headers["Access-Control-Allow-Methods"] = "GET, POST, OPTIONS"
        response.headers["Access-Control-Allow-Headers"] = "Content-Type"
        return response


@app.route("/predict", methods=["POST"])
def predict_route():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "No text provided"}), 400

    user_text = data.get("text")

    if user_text is None:
        return jsonify({"error": "No text provided"}), 400
    if not isinstance(user_text, str):
        return jsonify({"error": "'text' must be a string"}), 400
    if not user_text.strip():
        return jsonify({"error": "No text provided"}), 400

    try:
        result = predict(user_text)
        return jsonify({"prediction": result, "model": model_status()["model"], "replacement": True})
    except ValueError as e:
        return jsonify({"error": str(e)}), 400
    except RuntimeError as e:
        return jsonify({"error": str(e)}), 503
    except Exception as e:
        return jsonify({"error": f"Prediction failed: {str(e)}"}), 500


@app.route("/health", methods=["GET"])
def health():
    state = model_status()
    return jsonify({"status": "ok" if state["ready"] else "model_not_ready", **state}), (200 if state["ready"] else 503)


FRONTEND_DIR = os.path.realpath(os.path.join(os.path.dirname(__file__), "..", "frontend"))


@app.get("/")
def frontend_index():
    return send_from_directory(FRONTEND_DIR, "index.html")


@app.get("/<path:filename>")
def frontend_file(filename):
    return send_from_directory(FRONTEND_DIR, filename)


if __name__ == "__main__":
    print("[INFO] Server running")
    debug_mode = os.environ.get("FLASK_DEBUG", "0") == "1"
    app.run(host="127.0.0.1", port=5003, debug=debug_mode)
