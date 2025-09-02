Jarvis Voice Assistant

🧩 Overview

Jarvis is a voice-activated assistant that listens to voice commands and responds using text-to-speech.
It has **two running modes**:

* **Terminal Mode** → Run `main.py` for normal console-based interaction.
* **Web App Mode (Flask)** → Run `app.py` inside the `web/` directory to launch a web interface for Jarvis.

It uses:

* **Google Speech Recognition API** → For speech-to-text
* **GitHub's GPT Model** → For AI-powered responses
* **pyttsx3** → For text-to-speech

---
✨ Features
* 🎙️ Real-time voice interaction
* 👤 Creator recognition with fun responses
* 😂 Random humor injection
* 🤖 GPT-powered intelligent responses
* 🖥️ Dual mode (Terminal + Web App with Flask)
* 📴 Exit command (`exit`) to terminate

---
📦 Requirements

* Python 3.8+
* Dependencies:

  ```
  SpeechRecognition  
  pyttsx3  
  python-dotenv  
  openai  
  flask  
  ```

---

⚙️ Setup

1. Clone the repository:

```bash
git clone https://github.com/your-username/jarvis-voice-assistant.git
cd jarvis-voice-assistant
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Create `.env` file with your API keys:

```env
GITHUB_TOKEN=your_github_token_here
OPENAI_API_KEY=your_openai_key_here
```

---

🚀 Run the Application

🔹 Terminal Mode

```bash
python main.py
```

🔹 Web App Mode (Flask)

```bash
cd web
python app.py
```

Then open [http://localhost:8500](http://localhost:8500) in your browser.

---

📂 File Structure

```
.
├── main.py                        # Main entry (Terminal Mode)
├── app.py                         # Root app starter (optional shortcut)
├── modules/                       # Core functionality
│   ├── api_handler.py              # GPT integration
│   ├── speech_to_text.py           # Voice recognition
│   ├── text_to_speech.py           # Voice responses
│   └── __pycache__/                # Auto-generated cache files
│
├── web/                           # Web App (Flask)
│   ├── app.py                      # Flask entry point
│   ├── static/                     # Static assets
│   │   ├── response.mp3
│   │   ├── script.js
│   │   └── style.css
│   ├── templates/                  # HTML templates
│   │   └── index.html
│   └── __pycache__/                # Auto-generated cache files
│
├── config/                        # Configurations
│   └── config.json
│
├── data/                          # Data storage
│   └── chat_history.txt
│
├── jarvis_env/                    # Virtual environment (excluded)
│   ├── Include/
│   ├── Lib/
│   ├── Scripts/
│   └── pyvenv.cfg
│
├── .env                           # Environment variables (excluded)
├── .gitignore                     # Ignore unnecessary files
├── requirements.txt               # Python dependencies
├── requirements.md                # Dependencies explanation
└── README.md                      # Documentation
```
