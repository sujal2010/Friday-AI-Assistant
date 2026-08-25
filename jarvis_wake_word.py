import speech_recognition as sr
import pyttsx3
import time
import os
import webbrowser
import datetime

# =========================
# JARVIS
# =========================

engine = pyttsx3.init()
engine.setProperty("rate", 175)
engine.setProperty("volume", 1.0)

recognizer = sr.Recognizer()
mic = sr.Microphone()


def speak(text):
    print("JARVIS:", text)
    engine.say(text)
    engine.runAndWait()


def listen():
    with mic as source:
        try:
            print("\n🎤 Listening...")

            audio = recognizer.listen(
                source,
                timeout=5,
                phrase_time_limit=7
            )

        except sr.WaitTimeoutError:
            return ""

    try:
        print("🧠 Understanding...")

        command = recognizer.recognize_google(
            audio,
            language="en-IN"
        )

        command = command.lower().strip()

        print("YOU:", command)

        return command

    except sr.UnknownValueError:
        return ""

    except sr.RequestError:
        speak("Sir, speech recognition service is unavailable.")
        return ""


def is_exit_command(command):

    exit_words = [
        "exit",
        "stop",
        "quit",
        "close",
        "shutdown",
        "bye",
        "goodbye"
    ]

    # Remove wake word and common words
    cleaned = command.lower()

    cleaned = cleaned.replace("jarvis", "")
    cleaned = cleaned.replace("ok", "")
    cleaned = cleaned.replace("okay", "")
    cleaned = cleaned.strip()

    # Direct exit
    if cleaned in exit_words:
        return True

    # Exit phrases
    exit_phrases = [
        "exit jarvis",
        "stop jarvis",
        "close jarvis",
        "quit jarvis",
        "shutdown jarvis",
        "bye jarvis",
        "goodbye jarvis"
    ]

    for phrase in exit_phrases:
        if phrase in command.lower():
            return True

    return False


def execute_command(command):

    if not command:
        return True

    # =========================
    # EXIT
    # =========================

    if is_exit_command(command):
        speak("Goodbye, Sir.")
        return False

    # Remove Jarvis from command
    command = command.replace("jarvis", "").strip()
    command = command.replace("ok", "").strip()
    command = command.replace("okay", "").strip()

    # =========================
    # TIME
    # =========================

    if "time" in command:

        current_time = datetime.datetime.now().strftime(
            "%I:%M %p"
        )

        speak(
            f"Sir, the time is {current_time}"
        )

    # =========================
    # DATE
    # =========================

    elif "date" in command:

        today = datetime.datetime.now().strftime(
            "%d %B %Y"
        )

        speak(
            f"Sir, today is {today}"
        )

    # =========================
    # YOUTUBE
    # =========================

    elif "open youtube" in command:

        speak("Opening YouTube, Sir.")

        webbrowser.open(
            "https://www.youtube.com"
        )

    # =========================
    # GOOGLE
    # =========================

    elif "open google" in command:

        speak("Opening Google, Sir.")

        webbrowser.open(
            "https://www.google.com"
        )

    # =========================
    # CHROME
    # =========================

    elif "open chrome" in command:

        speak("Opening Chrome, Sir.")

        os.system("start chrome")

    # =========================
    # NOTEPAD
    # =========================

    elif "open notepad" in command:

        speak("Opening Notepad, Sir.")

        os.system("notepad")

    # =========================
    # CALCULATOR
    # =========================

    elif (
        "open calculator" in command
        or "open calc" in command
    ):

        speak("Opening Calculator, Sir.")

        os.system("start calc")

    # =========================
    # FILE EXPLORER
    # =========================

    elif (
        "open file explorer" in command
        or "open explorer" in command
    ):

        speak("Opening File Explorer, Sir.")

        os.system("explorer")

    # =========================
    # SEARCH
    # =========================

    elif command.startswith("search "):

        query = command.replace(
            "search ",
            "",
            1
        ).strip()

        speak(
            f"Searching for {query}, Sir."
        )

        webbrowser.open(
            "https://www.google.com/search?q="
            + query.replace(" ", "+")
        )

    # =========================
    # UNKNOWN
    # =========================

    else:

        speak(
            "Sorry Sir, I didn't understand."
        )

    return True


def main():

    speak(
        "Hello Sir. I am Jarvis. Your system is ready."
    )

    # Microphone calibration
    with mic as source:
        print("🎧 Calibrating microphone...")
        recognizer.adjust_for_ambient_noise(
            source,
            duration=1
        )

    speak("I am listening for Jarvis.")

    while True:

        # =========================
        # BACKGROUND / WAKE WORD
        # =========================
        command = listen()

        if not command:
            continue

        # Exit from background listener
        if is_exit_command(command):
            speak("Goodbye, Sir.")
            break

        # Ignore everything unless "Jarvis" was heard
        if "jarvis" not in command:
            continue

        # Remove wake word and filler words
        command = command.replace("jarvis", "").strip()
        command = command.replace("ok", "").strip()
        command = command.replace("okay", "").strip()

        # =========================
        # "JARVIS + COMMAND"
        # =========================
        if command:
            if not execute_command(command):
                break
            continue

        # =========================
        # ONLY "JARVIS"
        # =========================
        speak("Yes Sir. I am listening.")

        command = listen()

        if not command:
            continue

        if is_exit_command(command):
            speak("Goodbye, Sir.")
            break

        command = command.replace("jarvis", "").strip()
        command = command.replace("ok", "").strip()
        command = command.replace("okay", "").strip()

        if not execute_command(command):
            break

        time.sleep(0.1)


if __name__ == "__main__":
    main()