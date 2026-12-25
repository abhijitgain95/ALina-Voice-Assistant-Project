
import speech_recognition as sr


class VoiceListener:

    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()

    def listen(self):

        try:
            with self.microphone as source:

                print("Alina is listening...")

                self.recognizer.adjust_for_ambient_noise(
                    source,
                    duration=0.5
                )

                audio = self.recognizer.listen(
                    source,
                    timeout=5,
                    phrase_time_limit=10
                )

            print("Processing your voice...")

            text = self.recognizer.recognize_google(
                audio,
                language="en-IN"
            )

            print(f"You said: {text}")

            return text

        except sr.WaitTimeoutError:
            print("No speech detected.")
            return None

        except sr.UnknownValueError:
            print("Sorry, I could not understand.")
            return None

        except sr.RequestError as error:
            print(f"Speech recognition service error: {error}")
            return None

        except OSError as error:
            print(f"Microphone error: {error}")
            return None
