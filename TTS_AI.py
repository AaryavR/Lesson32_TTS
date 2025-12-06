import speech_recognition as sr
import pyttsx3
from googletrans import Translator
import threading

def speak(text, language="en"):
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)
    voices = engine.getProperty('voices')

    if len(voices) > 1:
        if language == "en":
            engine.setProperty('voice', voices[0].id)
        else:
            engine.setProperty('voice', voices[1].id)

    engine.say(text)
    engine.runAndWait()

def record_until_enter(recognizer, source):
    audio_data = []

    def listen_loop():
        while not stop_flag["stop"]:
            frame = recognizer.record(source, duration=0.5)
            audio_data.append(frame)

    stop_flag = {"stop": False}
    thread = threading.Thread(target=listen_loop)
    thread.start()

    input()
    stop_flag["stop"] = True
    thread.join()

    return b"".join([a.get_raw_data() for a in audio_data])


def speech_to_text():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("Press ENTER to stop recording...")
        print("Start speaking... (Press ENTER to stop)\n")

        audio_bytes = record_until_enter(recognizer, source)

        if len(audio_bytes) == 0:
            print("No audio captured.")
            return ""

        audio = sr.AudioData(audio_bytes, source.SAMPLE_RATE, source.SAMPLE_WIDTH)

    try:
        print("Recognising speech...")
        text = recognizer.recognize_google(audio, language="en-US")
        print("You said:", text)
        return text
    except Exception as e:
        print("Error:", e)
        return ""

def translate_text(text, target_language="es"):
    translator = Translator()
    translation = translator.translate(text, dest=target_language)
    print("Translated text:", translation.text)
    return translation.text

def display_language_options():
    print("Available translation languages:")
    print("1. Hindi (hi)")
    print("2. Tamil (ta)")
    print("3. Telugu (te)")
    print("4. Bengali (bn)")
    print("5. Marathi (mr)")
    print("6. Gujarati (gu)")
    print("7. Malayalam (ml)")
    print("8. Punjabi (pa)")
    print("Please select the target language number (1–8):")

    return {
        "1": "hi",
        "2": "ta",
        "3": "te",
        "4": "bn",
        "5": "mr",
        "6": "gu",
        "7": "ml",
        "8": "pa"
    }

def main():
    language_dict = display_language_options()
    choice = input("Enter number: ").strip()

    if choice not in language_dict:
        print("Invalid choice.")
        return

    target_lang = language_dict[choice]
    print(f"Selected language: {target_lang}")

    text = speech_to_text()
    if not text:
        print("No speech detected.")
        return

    translated = translate_text(text, target_lang)

    print("Speaking...")
    speak(translated, target_lang)

if __name__ == "__main__":
    main() 