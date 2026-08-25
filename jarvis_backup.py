import speech_recognition as sr
import pyttsx3
import webbrowser
import subprocess
import datetime
import urllib.parse
import time
import os

# ---------------- VOICE ENGINE ----------------

engine = pyttsx3.init()
engine.setProperty("rate", 170)
engine.setProperty("volume", 1.0)


def speak(text):
    print("JARVIS:", text)
    engine.say(text)
    engine.runAndWait()


# ---------------- SPEECH RECOGNIZER ----------------

recognizer = sr.Recognizer()

recognizer.energy_threshold = 300
recognizer.dynamic_energy_threshold = True
recognizer.pause_threshold = 0.8


# ---------------- LISTEN ----------------

def listen():

    with sr.Microphone() as source:

        print("\n🎤 Listening...")

        try:

            audio = recognizer.listen(
                source,
                timeout=5,
                phrase_time_limit=7
            )

            print("🧠 Understanding...")

            command = recognizer.recognize_google(
                audio,
                language="en-IN"
            )

            print("YOU:", command)

            return command.lower().strip()

        except sr.WaitTimeoutError:

            return ""

        except sr.UnknownValueError:

            return ""

        except sr.RequestError:

            speak("Speech recognition service is unavailable.")
            return ""


# ---------------- COMMAND EXECUTION ----------------

def execute_command(command):

    if not command:
        return True


    # EXIT

    if command in ["exit", "quit", "stop", "goodbye", "ok exit"]:

        speak("Goodbye Sir. Shutting down.")

        return False


    # TIME

    elif "time" in command or "kitne baje" in command or "samay" in command:

        current_time = datetime.datetime.now().strftime("%I:%M %p")

        speak(f"The current time is {current_time}, Sir.")


    # CHROME

    elif "chrome" in command:

        speak("Opening Chrome, Sir.")

        try:

            subprocess.Popen(
                r"C:\Program Files\Google\Chrome\Application\chrome.exe"
            )

        except FileNotFoundError:

            webbrowser.open("https://www.google.com")


    # YOUTUBE

    elif command == "youtube" or "open youtube" in command:

        speak("Opening YouTube, Sir.")

        webbrowser.open(
            "https://www.youtube.com"
        )


    # GOOGLE

    elif command == "google" or "open google" in command:

        speak("Opening Google, Sir.")

        webbrowser.open(
            "https://www.google.com"
        )


    # NOTEPAD

    elif "notepad" in command:

        speak("Opening Notepad, Sir.")

        subprocess.Popen("notepad.exe")


    # CALCULATOR

    elif "calculator" in command or "calc" in command:

        speak("Opening Calculator, Sir.")

        subprocess.Popen("calc.exe")


    # FILE EXPLORER

    elif "file explorer" in command:

        speak("Opening File Explorer, Sir.")

        subprocess.Popen("explorer.exe")


    # COMMAND PROMPT

    elif "command prompt" in command or command == "cmd":

        speak("Opening Command Prompt, Sir.")

        subprocess.Popen("cmd.exe")


    # POWERSHELL

    elif "powershell" in command:

        speak("Opening PowerShell, Sir.")

        subprocess.Popen("powershell.exe")


    # GOOGLE SEARCH

       # GOOGLE SEARCH - ENGLISH + HINDI
    elif (
        command.startswith("search ")
        or command.startswith("google ")
        or "google par" in command
        or "google pe" in command
    ):

        query = command

        query = query.replace("search ", "", 1)
        query = query.replace("google ", "", 1)
        query = query.replace("google par", "", 1)
        query = query.replace("google pe", "", 1)
        query = query.strip()

        if query:
            speak(f"Searching Google for {query}, Sir.")

            url = (
                "https://www.google.com/search?q="
                + urllib.parse.quote(query)
            )

            webbrowser.open(url)
        else:
            speak("What should I search for, Sir?")


    # YOUTUBE SEARCH

       # YOUTUBE SEARCH - ENGLISH + HINDI
    elif (
        command.startswith("play ")
        or "youtube par" in command
        or "youtube pe" in command
        or "youtube search" in command
    ):

        query = command

        query = query.replace("play ", "", 1)
        query = query.replace("youtube par", "", 1)
        query = query.replace("youtube pe", "", 1)
        query = query.replace("youtube search", "", 1)
        query = query.strip()

        if query:
            speak(f"Searching YouTube for {query}, Sir.")

            url = (
                "https://www.youtube.com/results?search_query="
                + urllib.parse.quote(query)
            )

            webbrowser.open(url)
        else:
            speak("What should I search on YouTube, Sir?")


       # VOLUME UP
    elif "volume up" in command or "increase volume" in command:
        speak("Increasing volume, Sir.")
        for _ in range(3):
            subprocess.run(
                ["powershell", "-Command",
                 "(New-Object -ComObject WScript.Shell).SendKeys([char]175)"],
                capture_output=True
            )

    # VOLUME DOWN
    elif "volume down" in command or "decrease volume" in command:
        speak("Decreasing volume, Sir.")
        for _ in range(3):
            subprocess.run(
                ["powershell", "-Command",
                 "(New-Object -ComObject WScript.Shell).SendKeys([char]174)"],
                capture_output=True
            )

       # UNMUTE
    elif "unmute" in command or "mute off" in command:
        speak("Unmuting the system, Sir.")
        subprocess.run(
            ["powershell", "-Command",
             "(New-Object -ComObject WScript.Shell).SendKeys([char]173)"],
            capture_output=True
        )

    # HINDI VOLUME UP
    elif (
        "volume badhao" in command
        or "volume badao" in command
        or "awaaz badhao" in command
        or "awaz badhao" in command
    ):
        speak("Volume badha raha hoon, Sir.")
        for _ in range(3):
            subprocess.run(
                ["powershell", "-Command",
                 "(New-Object -ComObject WScript.Shell).SendKeys([char]175)"],
                capture_output=True
            )

    # HINDI VOLUME DOWN
    elif (
        "volume kam karo" in command
        or "awaaz kam karo" in command
        or "awaz kam karo" in command
    ):
        speak("Volume kam kar raha hoon, Sir.")
        for _ in range(3):
            subprocess.run(
                ["powershell", "-Command",
                 "(New-Object -ComObject WScript.Shell).SendKeys([char]174)"],
                capture_output=True
            )

    # HINDI LOCK
    elif (
        "computer lock karo" in command
        or "computer ko lock karo" in command
        or "pc lock karo" in command
        or "lock karo" in command
    ):
        speak("Computer lock kar raha hoon, Sir.")
        os.system("rundll32.exe user32.dll,LockWorkStation") # MUTE
    elif "mute" in command:
        speak("Muting the system, Sir.")
        subprocess.run(
            ["powershell", "-Command",
             "(New-Object -ComObject WScript.Shell).SendKeys([char]173)"],
            capture_output=True
        )

    # LOCK COMPUTER
    elif "lock computer" in command or command == "lock":
        speak("Locking the computer, Sir.")
        os.system("rundll32.exe user32.dll,LockWorkStation")

    # SHUTDOWN
    elif "shutdown" in command:
        speak("Shutdown requested, Sir. Please confirm.")
        confirmation = listen()

        if "yes" in confirmation or "confirm" in confirmation:
            speak("Shutting down the computer, Sir.")
            os.system("shutdown /s /t 5")
        else:
            speak("Shutdown cancelled, Sir.")

    # RESTART
    elif "restart" in command:
        speak("Restart requested, Sir. Please confirm.")
        confirmation = listen()

        if "yes" in confirmation or "confirm" in confirmation:
            speak("Restarting the computer, Sir.")
            os.system("shutdown /r /t 5")
        else:
            speak("Restart cancelled, Sir.") # UNKNOWN

    else:

        speak(
            "Sorry Sir, I don't know that command yet."
        )


    return True


# ---------------- WAKE WORD MODE ----------------

speak(
    "Hello Sir. I am Jarvis. Say Jarvis when you need me."
)


running = True


while running:

    command = listen()


    if not command:

        continue


    # WAKE WORD

    if "jarvis" in command:

        speak(
            "Yes Sir, I'm listening."
        )

        time.sleep(0.3)


        # If command is already after Jarvis
        # Example: "Jarvis open YouTube"

        command_after_wake = command.replace(
            "jarvis",
            "",
            1
        ).strip()


        if command_after_wake:

            running = execute_command(
                command_after_wake
            )

        else:

            # Listen for the actual command

            command = listen()

            if command:

                running = execute_command(
                    command
                )