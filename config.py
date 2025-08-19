import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

FILENAME_PREFIX = "session_interview"
AUDIO_EXPIRATION_DAYS = 30
AI_NAME = "Interview Assistant"
AI_ROLE = "your friendly Career Assistant and Interviewer"

MAX_TURNS = 16
HOTKEY = "space"
WHISPER_MODEL = "base"
PAUSE_THRESHOLD = 2.0

GEMINI_MODEL_PRIMARY = "gemini-1.5-flash"
GEMINI_MODEL_FALLBACK = "gemini-pro"
