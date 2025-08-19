import speech_recognition as sr
from config import WHISPER_MODEL

def transcribe_audio(recognizer: sr.Recognizer, audio_data: sr.AudioData):
    if not audio_data:
        return None
    try:
        text = recognizer.recognize_whisper(audio_data, model=WHISPER_MODEL).strip()
        print(f'You said: "{text}"')
        return text
    except sr.UnknownValueError:
        print("Could not understand audio.")
        return None
    except Exception as e:
        print(f"Transcription error: {e}")
        return None
