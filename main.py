# main.py

import time
from datetime import datetime

# Corrected imports based on the project structure
from audio.recorder import initialize_recognizer, record_segment_push_to_talk
from audio.transcription import transcribe_audio
from audio.file_manager import save_wav_segment, cleanup_old_recordings
from audio.tts import speak_response
from utils.transcript import save_transcript
from ai.gemini_chat import initialize_gemini_chat
from ai.prompt import SYSTEM_PROMPT_TEMPLATE
from config import AI_NAME, AI_ROLE, FILENAME_PREFIX, MAX_TURNS


def main():
    """Main function to run the interview session."""

    # Clean up old recordings from previous sessions
    cleanup_old_recordings()

    # Initialize the speech recognizer and microphone
    recognizer = initialize_recognizer()
    if not recognizer:
        print("Failed to initialize microphone. Please check your audio devices.")
        return

    # ---- Get candidate details from user input ----
    print("--- Interview Setup ---")
    user_name = input("Please enter your full name: ").strip()
    job_role = input("Enter the job role you are applying for (e.g., Software Engineer): ").strip()
    job_level = input("Enter the position level (e.g., Junior, Mid-Level, Senior): ").strip()

    # ---- Dynamically create the system prompt using the template and user input ----
    system_prompt = SYSTEM_PROMPT_TEMPLATE.format(
        AI_NAME=AI_NAME,
        AI_ROLE=AI_ROLE,
        USER_NAME=user_name,
        JOB_ROLE=job_role,
        JOB_LEVEL=job_level
    )

    # ---- Initialize the Gemini chat session with the custom system prompt ----
    chat_session = initialize_gemini_chat(system_prompt)
    if not chat_session:
        print("Could not start a chat session with the AI. Please check your API key and configuration.")
        return

    # ---- Set up session tracking and filenames ----
    full_chat_history = []
    session_stamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    transcript_filename = f"{FILENAME_PREFIX}_{session_stamp}.txt"

    print("\n" + "=" * 60)
    print(f"Starting new interview session with {AI_NAME}.")
    print(f"Candidate: {user_name}, applying for {job_level} {job_role}")
    print(f"A maximum of {MAX_TURNS} turns will be conducted.")
    print("You can say 'goodbye' or 'thank you' to end the session early.")
    print("=" * 60)

    try:
        # ---- Start the conversation with a system-generated intro message to the AI ----
        # This message prompts the AI to deliver its first line based on the system prompt rules.
        initial_prompt = f"Start the interview now with {user_name} for the {job_level} {job_role} position."
        intro_response = chat_session.send_message(initial_prompt)

        # Ensure the AI gives a valid introductory response
        if not hasattr(intro_response, 'text') or not intro_response.text:
            print("\nError: The AI returned an empty response for the introduction.")
            return

        # Speak the AI's greeting and log it to our history
        speak_response(intro_response.text)
        full_chat_history.append({'role': 'model', 'text': intro_response.text})

        # ---- Main Interview Loop ----
        for turn_count in range(MAX_TURNS):
            print(f"\n--- Turn {turn_count + 1} of {MAX_TURNS} ---")

            # 1. Record audio from the user
            audio_data = record_segment_push_to_talk(recognizer)
            if not audio_data:
                print("Could not record audio. Please try again.")
                continue

            # 2. Transcribe the audio to text
            transcribed_text = transcribe_audio(recognizer, audio_data)
            if not transcribed_text:
                speak_response("Sorry, I didn't catch that. Could you please repeat yourself?")
                continue

            # 3. Log user's response and save their audio clip
            full_chat_history.append({'role': 'user', 'text': transcribed_text})
            save_wav_segment(audio_data, FILENAME_PREFIX, session_stamp)

            # Check for exit phrases
            if "goodbye" in transcribed_text.lower() or "thank you" in transcribed_text.lower():
                print("Exit phrase detected. Ending conversation.")
                speak_response("Thank you for your time. We'll be in touch. Have a great day!")
                break

            # 4. Send the user's text to Gemini and get a response
            print("   Thinking...")
            response = chat_session.send_message(transcribed_text)

            # Handle cases where the AI might return an empty response
            if not hasattr(response, 'text') or not response.text:
                ai_reply = "I'm sorry, I seem to have lost my train of thought. Let's move on to the next question."
                print("Warning: Gemini returned an empty response. Using a fallback reply.")
            else:
                ai_reply = response.text.strip()

            # 5. Speak the AI's response and log it
            speak_response(ai_reply)
            full_chat_history.append({'role': 'model', 'text': ai_reply})

        else: # This block runs if the for loop completes without a `break`
            print("\nMaximum number of turns reached. Ending session.")
            speak_response("That's all the time we have for today. Thank you for the interview. We'll be in touch.")

    except Exception as e:
        print(f"\nAn unexpected error occurred during the interview: {e}")
    finally:
        # Save the full conversation transcript regardless of how the session ends
        save_transcript(transcript_filename, full_chat_history)
        print("Session ended.")


if __name__ == "__main__":
    main()