import hashlib
# This is used to hash passwords.
import random
import pyttsx3
from datetime import datetime



def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()# This changes the result into a readable long string.
# This changes the password from ordinary text into bytes so hashing can work.
# I also applied a hashing method called SHA-256.
# I used the hashing function to convert passwords before storing them in the database.


def get_current_datetime():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def get_current_date():
    return datetime.now().strftime("%Y-%m-%d")


def get_motivation_quote():
    quotes = [
        "Take care of yourself one step at a time.",
        "Your wellbeing matters every day.",
        "Small progress is still progress.",
        "Rest is part of productivity.",
        "A healthy mind helps you learn better.",
        "You do not need to do everything at once.",
        "Every day is a new chance to feel better.",
        "Be kind to yourself today."
    ]
    return random.choice(quotes)

def get_reflection_prompt():
    prompts = [
        "What made you feel this way today?",
        "What challenged you most today?",
        "What is one good thing that happened today?",
        "What would help you feel better after today?",
        "Did anything make you feel stressed or overwhelmed today?",
        "What is one small thing you can do for yourself today?",
        "How did your academic work affect your mood today?",
        "What are you grateful for today?"
    ]
    return random.choice(prompts)

def speak_text(text):
    try:
        engine = pyttsx3.init()
        engine.setProperty("rate", 160)
        # Controls speaking speed.
        engine.setProperty("volume", 1.0)
        engine.say(text)
        engine.runAndWait()
        # Makes the engine actually speak the text.
    except Exception as e:
        print("Text-to-speech error:", e)

    # TRY/EXCEPT: Makes the engine actually speak the text.

def center_window(window, width=900, height=600):
    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()

    x = int((screen_width / 2) - (width / 2))
    y = int((screen_height / 2) - (height / 2))

    window.geometry(f"{width}x{height}+{x}+{y}")