import os
import requests
from flask import Flask, request, jsonify
from auth import token_required
from validate import validate_input
from output_scanner import scan_output

app = Flask(__name__)

OLLAMA_URL = os.environ.get("OLLAMA_URL", "http://localhost:11434/api/generate")
OLLAMA_MODEL = os.environ.get("OLLAMA_MODEL", "llama3")

@app.route("/chat", methods=["POST"])
@token_required
def chat():
    body = request.get_json(silent=True) or {}
    user_message = body.get("message", "")

    is_valid, reason = validate_input(user_message)
    if not is_valid:
        return jsonify({"error": "Request blocked by input validation", "reason": reason}), 400

    try:
        resp = requests.post(
            OLLAMA_URL,
            json={"model": OLLAMA_MODEL, "prompt": user_message, "stream": False},
            timeout=30,
        )
        resp.raise_for_status()
        model_reply = resp.json().get("response", "")
    except requests.RequestException as e:
        return jsonify({"error": "Model call failed", "detail": str(e)}), 502

    safe_reply, was_blocked = scan_output(model_reply)
    if was_blocked:
        return jsonify({"error": "Response blocked by output scanner"}), 200

    return jsonify({"response": safe_reply}), 200

if __name__ == "__main__":
    app.run(port=5000)
