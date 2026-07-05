"""
voice_output_module.py
Offline text-to-speech using pyttsx3, so RailwayAI can speak its answers
back to the passenger without needing an internet connection for this step.
"""

import pyttsx3


def convert_to_speech(text: str, rate: int = 170, volume: float = 1.0) -> None:
    """
    Speaks the given text aloud using the system's TTS engine.
    A fresh engine instance is created per call to avoid the "runAndWait
    only works once" issue some platforms have with pyttsx3.
    """
    if not text:
        return

    engine = pyttsx3.init()
    engine.setProperty("rate", rate)
    engine.setProperty("volume", volume)
    engine.say(text)
    engine.runAndWait()
    engine.stop()
