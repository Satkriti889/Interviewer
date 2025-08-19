import pyttsx3
from config import AI_NAME

def speak_response(response_text: str):
    if not response_text:
        return
    print(f"\n{AI_NAME}: {response_text}\n")
    try:
        engine = pyttsx3.init()
        engine.setProperty("rate", 200)
        engine.setProperty("volume", 1.0)

        voices = engine.getProperty("voices")
        for v in voices:
            if "english" in v.name.lower() and "david" in v.name.lower():
                engine.setProperty("voice", v.id)
                break

        engine.say(response_text)
        engine.runAndWait()
        engine.stop()
    except Exception as e:
        print(f"Error in TTS playback: {e}")
