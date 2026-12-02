import io
import speech_recognition as sr


def transcribe_audio(audio_bytes: bytes) -> dict:
    """Convert recorded WAV audio bytes into text.

    Returns:
        {"ok": True, "text": "..."} on success
        {"ok": False, "error": "..."} if the audio was unclear or service failed
    """
    if not audio_bytes:
        return {"ok": False, "error": "No audio recorded. Please try again."}

    recognizer = sr.Recognizer()
    try:
        with sr.AudioFile(io.BytesIO(audio_bytes)) as source:
            audio_data = recognizer.record(source)
        text = recognizer.recognize_google(audio_data)
        return {"ok": True, "text": text.strip()}
    except sr.UnknownValueError:
        return {
            "ok": False,
            "error": "Sorry, I could not hear that clearly. Please speak again or type your message.",
        }
    except sr.RequestError:
        return {
            "ok": False,
            "error": "Voice transcription service is temporarily unavailable. Please type your message.",
        }
    except Exception as error:
        return {"ok": False, "error": f"Could not process audio: {error}"}
