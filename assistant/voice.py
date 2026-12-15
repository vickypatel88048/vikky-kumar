"""Speech recognition and text-to-speech helpers."""
import pyttsx3
import speech_recognition as sr


class Voice:
    def __init__(self, language: str = "en-IN"):
        self.language = language
        self.recognizer = sr.Recognizer()
        self.speaker = pyttsx3.init()
        self.speaker.setProperty("rate", 175)

    def say(self, message: str) -> None:
        print("Vicky AI:", message)
        self.speaker.say(message)
        self.speaker.runAndWait()

    def listen(self) -> str | None:
        try:
            with sr.Microphone() as source:
                print("Listening...")
                self.recognizer.adjust_for_ambient_noise(source, duration=0.4)
                audio = self.recognizer.listen(source, timeout=6, phrase_time_limit=6)
            try:
                result = self.recognizer.recognize_google(audio, language=self.language)
                print("You:", result)
                return result
            except sr.UnknownValueError:
                self.say("Sorry, I did not catch that. Please repeat.")
            except sr.RequestError:
                self.say("Speech recognition is unavailable. Check your internet connection.")
        except sr.WaitTimeoutError:
            pass
        except OSError as exc:
            self.say(f"Microphone problem: {exc}")
        return None
