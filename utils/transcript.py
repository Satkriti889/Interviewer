from datetime import datetime
from config import AI_NAME
import json

def save_transcript(filename, chat_history):
    """Save the human-readable interview transcript."""
    if not chat_history:
        print("No conversation recorded.")
        return

    text = f"Interview Session: {datetime.now()}\nAI Interviewer: {AI_NAME}\n{'='*60}\n\n"
    for entry in chat_history:
        speaker = "You" if entry["role"] == "user" else AI_NAME
        text += f"{speaker}:\n{entry['text']}\n\n"

    try:
        with open(filename, "w", encoding="utf-8") as f:
            f.write(text)
        print(f"Transcript saved to {filename}")
    except Exception as e:
        print(f"Error saving transcript: {e}")


def save_history_json(filename, chat_session):
    """Save Gemini's internal chat history (for persistent memory)."""
    try:
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(chat_session.history, f, indent=2)
        print(f"Conversation history saved to {filename}")
    except Exception as e:
        print(f"Error saving history: {e}")


def load_history_json(filename, model):
    """Load a previous history file into a new chat session."""
    try:
        with open(filename, "r", encoding="utf-8") as f:
            history = json.load(f)
        return model.start_chat(history=history)
    except Exception as e:
        print(f"Error loading history: {e}")
        return model.start_chat(history=[])


def build_contextual_prompt(system_prompt, history, new_user_input):
    """
    Combine system instruction, past chat history, and the new input.
    """
    conversation = ""
    for entry in history:
        speaker = "User" if entry["role"] == "user" else "AI"
        conversation += f"{speaker}: {entry['text']}\n"
    
    conversation += f"User: {new_user_input}\nAI:"
    return f"{system_prompt}\n\nConversation so far:\n{conversation}"
