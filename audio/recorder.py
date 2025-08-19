from pynput import keyboard
import speech_recognition as sr
from config import HOTKEY, PAUSE_THRESHOLD, AI_NAME

def initialize_recognizer():
    recognizer = sr.Recognizer()
    recognizer.pause_threshold = PAUSE_THRESHOLD
    try:
        with sr.Microphone() as source:
            print("Calibrating microphone...")
            recognizer.adjust_for_ambient_noise(source, duration=2)
            print("Calibration complete.")
        return recognizer
    except Exception as e:
        print(f"Error accessing mic: {e}")
        return None

def record_segment_push_to_talk(recognizer: sr.Recognizer):
    def on_press(key):
        if key == keyboard.Key.space:
            return False
    print(f"Press [SPACE] to speak to {AI_NAME}...")
    with keyboard.Listener(on_press=on_press) as listener:
        listener.join()
    try:
        with sr.Microphone() as source:
            print("▶ Recording...")
            audio = recognizer.listen(source)
            print("⏹ Recording stopped.")
            return audio
    except Exception as e:
        print(f"Recording error: {e}")
        return None
