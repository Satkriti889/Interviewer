import os, time
from datetime import datetime
from config import AUDIO_EXPIRATION_DAYS, FILENAME_PREFIX

def save_wav_segment(audio_data, prefix, session_stamp):
    segment_stamp = datetime.now().strftime("%H-%M-%S")
    filename = f"{prefix}_{session_stamp}_{segment_stamp}.wav"
    try:
        with open(filename, "wb") as f:
            f.write(audio_data.get_wav_data())
        print(f"Saved audio: {filename}")
    except Exception as e:
        print(f"Error saving audio: {e}")

def cleanup_old_recordings():
    now = time.time()
    expiration_seconds = AUDIO_EXPIRATION_DAYS * 24 * 3600
    for filename in os.listdir("."):
        if filename.startswith(FILENAME_PREFIX) and filename.endswith(".wav"):
            file_path = os.path.join(".", filename)
            if (now - os.path.getmtime(file_path)) > expiration_seconds:
                os.remove(file_path)
                print(f"Deleted old file: {filename}")
