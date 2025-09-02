import pyttsx3

def speak_text(text):
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[0].id)  # change 0 to 1 for female voice
    engine.setProperty('rate', 150)
    engine.say(text)
    engine.runAndWait()
