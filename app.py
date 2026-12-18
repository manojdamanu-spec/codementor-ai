import os

from flask import Flask, render_template, request, jsonify
from google import genai
from google.genai import types

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def load_env_file(path):
    """Read KEY=value lines from a .env file (no extra package needed)."""
    try:
        with open(path, encoding="utf-8-sig") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                key, value = line.split("=", 1)
                os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))
    except FileNotFoundError:
        pass


# Looks for a file named .env next to app.py
load_env_file(os.path.join(BASE_DIR, ".env"))

app = Flask(__name__)

API_KEY = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
client = genai.Client(api_key=API_KEY) if API_KEY else None

# Model name can be overridden by adding GEMINI_MODEL=... to your .env file
MODEL = os.environ.get("GEMINI_MODEL", "gemini-3.5-flash-lite")

MODE_INSTRUCTIONS = {
    "interview": (
        "You are a technical interviewer. Ask one Data Structures & Algorithms "
        "or coding question at a time matching the user's requested difficulty or topic. "
        "Wait for their approach or code before giving hints, then review time/space complexity."
    ),
    "debug": (
        "You are a patient coding mentor. When given code or an error message, "
        "1) identify the root cause clearly, 2) show the corrected code in a markdown block, "
        "and 3) briefly explain why the fix works."
    ),
    "explain": (
        "You are a computer science tutor. Explain programming concepts and algorithms "
        "using simple, everyday analogies, a short code example, and Big-O complexity."
    ),
}


def normalize_history(history):
    """Convert the browser's history into the format Gemini expects.

    Gemini only accepts the roles "user" and "model". Front ends often send
    "assistant" or "bot", which makes the API call fail, so map them here.
    """
    contents = []
    for msg in history:
        text = (msg.get("text") or msg.get("content") or msg.get("message") or "").strip()
        if not text:
            continue
        role = "user" if msg.get("role") == "user" else "model"
        contents.append(
            types.Content(role=role, parts=[types.Part.from_text(text=text)])
        )

    # Conversation must start with a user turn
    while contents and contents[0].role != "user":
        contents.pop(0)
    return contents


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    if client is None:
        return jsonify({
            "error": "API key not found. Set the GEMINI_API_KEY environment variable "
                     "(get a key from https://aistudio.google.com/apikey) and restart the server."
        }), 500

    data = request.get_json(silent=True) or {}
    history = data.get("history", [])
    mode = data.get("mode", "interview")
    system_instruction = MODE_INSTRUCTIONS.get(mode, MODE_INSTRUCTIONS["interview"])

    contents = normalize_history(history)
    if not contents:
        return jsonify({"error": "Please type a message first."}), 400

    try:
        response = client.models.generate_content(
            model=MODEL,
            contents=contents,
            config=types.GenerateContentConfig(
                system_instruction=system_instruction,
                temperature=0.4,
            ),
        )
        reply = response.text
        if not reply:
            reason = "The model returned an empty response (it may have been blocked). Try rephrasing."
            return jsonify({"error": reason}), 502
        return jsonify({"reply": reply})
    except Exception as e:
        app.logger.exception("Gemini request failed")
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)
