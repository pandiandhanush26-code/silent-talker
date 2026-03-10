import threading
import pyttsx3


def _speak(text: str) -> None:
    """
    Blocking text-to-speech call using pyttsx3.

    This mirrors the original behavior: a new engine is created
    for each utterance, with the same speaking rate.
    """
    engine = pyttsx3.init()
    engine.setProperty("rate", 170)
    engine.say(text)
    engine.runAndWait()
    engine.stop()


def speak_async(text: str) -> None:
    """
    Non-blocking wrapper that speaks `text` on a background thread.

    This is what the video streaming loop should call so that
    speech does not block frame generation.
    """
    if not text:
        return
    thread = threading.Thread(target=_speak, args=(text,))
    thread.daemon = True
    thread.start()

