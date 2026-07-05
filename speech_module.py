"""
speech_module.py
Speech-to-text using the SpeechRecognition library (Google Web Speech API
backend). This runs on the client machine/microphone, so it's used by
local/CLI testing rather than the deployed Flask server directly.
"""

import speech_recognition as sr


def capture_voice_input(timeout: int = 5, phrase_time_limit: int = 8) -> str:
    """
    Listens on the default microphone and returns recognized text.
    Returns an empty string (and prints a helpful message) on failure,
    so calling code can decide how to handle silence/errors.
    """
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("Adjusting for ambient noise... please wait.")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        print("Listening... speak now.")
        try:
            audio = recognizer.listen(
                source, timeout=timeout, phrase_time_limit=phrase_time_limit
            )
        except sr.WaitTimeoutError:
            print("No speech detected within timeout.")
            return ""

    try:
        text = recognizer.recognize_google(audio)
        print(f"Recognized: {text}")
        return text
    except sr.UnknownValueError:
        print("Could not understand audio. Please try again.")
        return ""
    except sr.RequestError as e:
        print(f"Speech recognition service error: {e}")
        return ""
