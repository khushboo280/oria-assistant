import os 
from dotenv import load_dotenv

load_dotenv()

ASSISTANT_NAME = "Oria"
WAKE_WORD = "oria"
GROQ_MODEL = "llama-3.1-8b-instant"
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

MAX_MEMORY_MESSAGES = 10
SPEECH_LANGUAGE = "en-US"
SPEECH_RATE = 175