import os
from dotenv import load_dotenv
from openai import OpenAI

# ========================
# Load API Key from .env
# ========================
load_dotenv()
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")

if not GITHUB_TOKEN:
    raise ValueError("GITHUB_TOKEN not found in environment variables!")

# ========================
# Setup GitHub GPT client
# ========================
client = OpenAI(
    base_url="https://models.github.ai/inference",
    api_key=GITHUB_TOKEN
)

# ========================
# Function to send message and get response
# ========================
def ask_gpt(message, model_name="openai/gpt-4o", temperature=1.0, top_p=1.0, max_tokens=1000):
    """
    Send a message to GitHub GPT and return the response text.
    """
    response = client.chat.completions.create(
        messages=[
            {"role": "system", "content": "You are Jarvis, a helpful AI assistant created by Sobhan. If someone asks who created you, you must mention that Sobhan created you."},
            {"role": "user", "content": message}
        ],
        model=model_name,
        temperature=temperature,
        top_p=top_p,
        max_tokens=max_tokens
    )
    return response.choices[0].message.content
