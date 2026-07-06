import speech_recognition as sr
from datetime import datetime
import os

recognizer = sr.Recognizer()

LANGUAGES = {
    "1": ("English", "en-US"),
    "2": ("Hindi", "hi-IN"),
    "3": ("Gujarati", "gu-IN")
}


def save_to_file(text):
    with open("output.txt", "a", encoding="utf-8") as file:
        file.write(f"[{datetime.now().strftime('%d-%m-%Y %H:%M:%S')}] {text}\n")


print("=" * 45)
print("         SPEECH TO TEXT SYSTEM")
print("=" * 45)

print("\nChoose Language:\n")
print("1. English")
print("2. Hindi")
print("3. Gujarati")

choice = input("\nEnter choice: ")

if choice not in LANGUAGES:
    print("Invalid choice.")
    exit()

language_name, language_code = LANGUAGES[choice]

print(f"\nLanguage Selected: {language_name}")
print("\nPress ENTER to start listening.")
print("Type 'q' and press ENTER to quit.\n")

while True:

    command = input("> ")

    if command.lower() == "q":
        print("\nExiting...")
        break

    try:

        with sr.Microphone() as source:

            recognizer.adjust_for_ambient_noise(source, duration=1)

            print("\n🎤 Listening...")

            audio = recognizer.listen(
                source,
                timeout=10,
                phrase_time_limit=10
            )

        print("Recognizing...")

        text = recognizer.recognize_google(
            audio,
            language=language_code
        )

        print("\nYou said:")
        print(text)

        save_to_file(text)

        print("\n✅ Saved to output.txt\n")

    except sr.WaitTimeoutError:
        print("\n⌛ No speech detected.\n")

    except sr.UnknownValueError:
        print("\n❌ Couldn't understand.\n")

    except sr.RequestError:
        print("\n🌐 Internet error.\n")

    except Exception as e:
        print(e)