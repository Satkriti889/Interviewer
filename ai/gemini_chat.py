import google.generativeai as genai
import os
from config import API_KEY, GEMINI_MODEL_PRIMARY, GEMINI_MODEL_FALLBACK

def initialize_gemini_chat(system_prompt: str) -> genai.ChatSession | None:
    """
    Configures the API and starts a new chat session with a custom system prompt.
    Returns a chat session that maintains history across turns.
    """
    if not API_KEY:
        print("Error: Gemini API key not found in .env or environment variables.")
        return None

    try:
        genai.configure(api_key=API_KEY.strip())
        model = genai.GenerativeModel(
            GEMINI_MODEL_PRIMARY,
            system_instruction=system_prompt
        )
        chat = model.start_chat(history=[])
        return chat

    except Exception as e:
        print(f"Error configuring primary model ({GEMINI_MODEL_PRIMARY}): {e}")
        try:
            print("Attempting to use fallback model...")
            model = genai.GenerativeModel(
                GEMINI_MODEL_FALLBACK,
                system_instruction=system_prompt
            )
            chat = model.start_chat(history=[])
            return chat
        except Exception as e2:
            print(f"Fallback model error ({GEMINI_MODEL_FALLBACK}): {e2}")
            return None
