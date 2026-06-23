import speech_recognition as sr
import pyttsx3

engine = pyttsx3.init()


def speak(text):

    print(text)

    engine.say(text)

    engine.runAndWait()


def listen():

    recognizer = sr.Recognizer()

    with sr.Microphone() as source:

        print("Listening...")

        recognizer.adjust_for_ambient_noise(source)

        try:

            audio = recognizer.listen(
                source,
                timeout=5,
                phrase_time_limit=5
            )

            command = recognizer.recognize_google(audio)

            print(f"You said: {command}")

            return command.lower()

        except sr.WaitTimeoutError:

            print("No voice detected.")

            return ""

        except Exception as e:

            print(f"Speech Error: {e}")

            return ""