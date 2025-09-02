from modules.speech_to_text import listen_from_mic
from modules.text_to_speech import speak_text
from modules.api_handler import ask_gpt
import random

# List of fun responses about the creator
CREATOR_RESPONSES = [
    "I was created by Sobhan! The genius behind me 😎",
    "Sobhan made me! He says hi 👋",
    "My creator is Sobhan. Don’t tell anyone, it’s our secret 🤫",
    "Sobhan built me so I can help awesome people like you!",
    "I was programmed by Sobhan. Yes, the legend himself 🏆"
]

# List of funny jokes to sprinkle in
FUN_JOKES = [
    "By the way, did you hear about the AI that went on vacation? It needed a break from Sobhan’s genius code 😅",
    "I could tell you a joke, but Sobhan programmed me to be too smart for most humans!",
    "Fun fact: Sobhan trained me to laugh at his own jokes 😏"
]

def main():
    print("Jarvis is online! Say 'exit' to quit. 🤖")
    
    while True:
        user_text = listen_from_mic()
        if user_text.lower() == "exit":
            speak_text("Goodbye! See you later.")
            break

        # Easter Egg: questions about creator
        if any(phrase in user_text.lower() for phrase in ["who made you", "who created you", "who is your creator"]):
            ai_response = random.choice(CREATOR_RESPONSES)
            # Add a small chance for a funny joke
            if random.random() < 0.5:
                ai_response += " " + random.choice(FUN_JOKES)
        else:
            ai_response = ask_gpt(user_text)

        print(f"Jarvis: {ai_response}")
        speak_text(ai_response)

if __name__ == "__main__":
    main()
