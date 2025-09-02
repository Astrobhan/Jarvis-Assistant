import sys
import os

# ========================
# Add parent folder to sys.path so Python can find modules/
# ========================
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from flask import Flask, render_template, request, jsonify
from modules.api_handler import ask_gpt
import pyttsx3

# ========================
# Initialize Flask and TTS engine
# ========================
app = Flask(__name__)
tts_engine = pyttsx3.init()

# ========================
# Home route
# ========================
@app.route("/")
def index():
    return render_template("index.html")

# ========================
# Endpoint to ask Jarvis
# ========================
@app.route("/chat", methods=["POST"])
def chat():
    user_input = request.json.get("message")
    ai_response = ask_gpt(user_input)
    
    return jsonify({"response": ai_response})

# ========================
# Run Flask server
# ========================
if __name__ == "__main__":
    print("Jarvis Web is online! Open your browser at http://0.0.0.0:8500")
    app.run(host="0.0.0.0", port=8500, debug=True)
