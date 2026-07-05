from flask import Flask, request, jsonify
from dotenv import load_dotenv

from trains_database import get_all_trains, get_train_by_number
from search_logic import build_context_for_query
from ai_logic import get_ai_response
from speech_module import capture_voice_input
from voice_output_module import convert_to_speech

load_dotenv()

app = Flask(__name__)


@app.route("/health", methods=["GET"])
def health():
    """Simple health check endpoint."""
    return jsonify({"status": "ok", "service": "RailwayAI"}), 200


@app.route("/trains", methods=["GET"])
def list_trains():
    """Return the full mock train database."""
    return jsonify({"trains": get_all_trains()}), 200


@app.route("/trains/<train_number>", methods=["GET"])
def get_train(train_number):
    """Return a single train by its train number."""
    train = get_train_by_number(train_number)
    if train is None:
        return jsonify({"error": f"Train {train_number} not found"}), 404
    return jsonify({"train": train}), 200


@app.route("/query", methods=["POST"])
def query():
    """
    Accepts a JSON body: {"query": "when does the Tamil Nadu Express leave?"}
    Returns: {"query": ..., "response": ...}
    """
    data = request.get_json(silent=True) or {}
    user_query = data.get("query", "").strip()

    if not user_query:
        return jsonify({"error": "Missing 'query' field in request body"}), 400

    context = build_context_for_query(user_query)
    response_text = get_ai_response(user_query, context)

    return jsonify({"query": user_query, "response": response_text}), 200


@app.route("/voice-query", methods=["POST"])
def voice_query():
    """
    Captures voice input from the server's microphone (intended for local
    demo use), sends it to Claude, then speaks the response aloud via TTS.
    Also returns the text so it can be displayed in a UI.
    """
    user_query = capture_voice_input()

    if not user_query:
        return jsonify({"error": "No speech detected or could not understand audio"}), 400

    context = build_context_for_query(user_query)
    response_text = get_ai_response(user_query, context)

    convert_to_speech(response_text)

    return jsonify({"query": user_query, "response": response_text}), 200


if __name__ == "__main__":
    app.run(debug=True, port=5000)
