import speech_recognition as sr
import pyttsx3
import webbrowser
import subprocess
import datetime
import time
import urllib.parse

WAKE_WORD = "jarvis"

recognizer = sr.Recognizer()
recognizer.dynamic_energy_threshold = True
recognizer.pause_threshold = 0.7

engine = pyttsx3.init()
engine.setProperty("rate", 175)
engine.setProperty("volume", 1.0)

assistant_active = False


def speak(text):
    print(f"JARVIS: {text}")
    try:
        engine.say(text)
        engine.runAndWait()
    except Exception as e:
        print("TTS ERROR:", e)


def listen(timeout=None, phrase_time_limit=6):
    try:
        with sr.Microphone() as source:
            audio = recognizer.listen(
                source,
                timeout=timeout,
                phrase_time_limit=phrase_time_limit
            )

        try:
            text = recognizer.recognize_google(
                audio,
                language="en-IN"
            ).lower().strip()

            print(f"USER: {text}")
            return text

        except sr.UnknownValueError:
            return ""

        except sr.RequestError:
            print("Speech recognition service is unavailable.")
            return ""

    except sr.WaitTimeoutError:
        return ""

    except Exception as e:
        print("MIC ERROR:", e)
        time.sleep(0.5)
        return ""


def open_google():
    speak("Opening Google, Sir.")
    webbrowser.open("https://www.google.com")


def open_youtube():
    speak("Opening YouTube, Sir.")
    webbrowser.open("https://www.youtube.com")


def open_chrome():
    speak("Opening Chrome, Sir.")
    subprocess.Popen("start chrome", shell=True)


def tell_time():
    current_time = datetime.datetime.now().strftime("%I:%M %p")
    speak(f"The time is {current_time}, Sir.")


def tell_date():
    today = datetime.datetime.now().strftime("%d %B %Y")
    speak(f"Today is {today}, Sir.")


def search_google(query):
    query = query.strip()
    if query:
        speak(f"Searching Google for {query}, Sir.")
        url = "https://www.google.com/search?q=" + urllib.parse.quote_plus(query)
        webbrowser.open(url)


def play_youtube(query):
    query = query.strip()
    if query:
        speak(f"Searching YouTube for {query}, Sir.")
        url = (
            "https://www.youtube.com/results?search_query="
            + urllib.parse.quote_plus(query)
        )
        webbrowser.open(url)


def volume_up():
    for _ in range(3):
        subprocess.run(
            [
                "powershell",
                "-Command",
                "(New-Object -ComObject WScript.Shell).SendKeys([char]175)"
            ],
            capture_output=True
        )
    speak("Volume increased, Sir.")


def volume_down():
    for _ in range(3):
        subprocess.run(
            [
                "powershell",
                "-Command",
                "(New-Object -ComObject WScript.Shell).SendKeys([char]174)"
            ],
            capture_output=True
        )
    speak("Volume decreased, Sir.")


def mute():
    subprocess.run(
        [
            "powershell",
            "-Command",
            "(New-Object -ComObject WScript.Shell).SendKeys([char]173)"
        ],
        capture_output=True
    )
    speak("Mute toggled, Sir.")


def lock_computer():
    speak("Computer lock kar raha hoon, Sir.")
    subprocess.run(
        "rundll32.exe user32.dll,LockWorkStation",
        shell=True
    )


def open_notepad():
    speak("Opening Notepad, Sir.")
    subprocess.Popen("notepad.exe")


def open_calculator():
    speak("Opening Calculator, Sir.")
    subprocess.Popen("calc.exe")


def open_file_explorer():
    speak("Opening File Explorer, Sir.")
    subprocess.Popen("explorer.exe")


def open_task_manager():
    speak("Opening Task Manager, Sir.")
    subprocess.Popen("taskmgr.exe")

def close_app(app_name):
    process_map = {
        "chrome": "chrome.exe",
        "google chrome": "chrome.exe",
        "notepad": "notepad.exe",
        "calculator": "CalculatorApp.exe",
        "calc": "CalculatorApp.exe"
    }

    process = process_map.get(app_name.lower().strip())

    if process:
        speak(f"Closing {app_name}, Sir.")
        subprocess.run(
            ["taskkill", "/F", "/IM", process],
            capture_output=True
        )
    else:
        speak("I don't know that application yet, Sir.")


def shutdown_computer():
    speak("Shutting down the computer, Sir.")
    subprocess.Popen("shutdown /s /t 5", shell=True)


def restart_computer():
    speak("Restarting the computer, Sir.")
    subprocess.Popen("shutdown /r /t 5", shell=True)


def is_sleep_command(command):
    command = command.lower().strip()

    sleep_commands = {
        "exit",
        "quit",
        "goodbye",
        "bye",
        "stop jarvis",
        "jarvis exit",
        "jarvis quit",
        "jarvis goodbye",
        "jarvis bye",
        "sleep",
        "sleep jarvis",
        "go to sleep",
    }

    return command in sleep_commands


def remove_wake_word(command):
    command = command.lower().strip()

    if command == WAKE_WORD:
        return ""

    if command.startswith(WAKE_WORD + " "):
        return command[len(WAKE_WORD):].strip()

    return command


def handle_command(command):
    global assistant_active

    if not command:
        return

    command = command.lower().strip()

    # EXIT means SLEEP, NOT program shutdown.
    if is_sleep_command(command):
        speak(
            "Goodbye Sir. I am going to sleep. "
            "Say Jarvis when you need me."
        )
        assistant_active = False
        return

    # Allow commands such as "Jarvis open Google".
    command = remove_wake_word(command)

    if not command:
        speak("Yes Sir. I am listening.")
        return

    if command in (
        "open task manager",
        "task manager",
        "open taskmgr",
        "taskmgr"
    ):
        open_task_manager()

    elif command in ("open google", "google"):
        open_google()

    elif command in ("open youtube", "youtube"):
        open_youtube()

    elif command in ("open chrome", "chrome"):
        open_chrome()

    elif command in ("open notepad", "notepad"):
        open_notepad()

    elif command in ("open calculator", "open calc", "calculator", "calc"):
        open_calculator()

    elif command in (
        "open file explorer",
        "open explorer",
        "file explorer",
        "explorer"
    ):
        open_file_explorer()

    elif "what is the time" in command or command == "time":
        tell_time()

    elif "date" in command or "today's date" in command:
        tell_date()

    elif command.startswith("search "):
        search_google(command[7:].strip())

    elif command.startswith("play "):
        play_youtube(command[5:].strip())

    elif "volume up" in command or "increase volume" in command:
        volume_up()

    elif "volume down" in command or "decrease volume" in command:
        volume_down()

    elif command == "mute" or "jarvis mute" in command:
        mute()

    elif "computer lock" in command or "lock computer" in command:
        lock_computer()

    elif command.startswith("close "):
        app_name = command[6:].strip()
        close_app(app_name)

    elif command in ("shutdown computer", "shutdown pc", "shutdown"):
        shutdown_computer()

    elif command in ("restart computer", "restart pc", "restart"):
        restart_computer()

    elif command in ("hello", "hi", "hey"):
        speak("Hello Sir. How can I help you?")

    elif "how are you" in command:
        speak("I am working perfectly, Sir.")

    else:
        speak("Sorry Sir, I didn't understand.")


def calibrate_microphone():
    print("🎧 Calibrating microphone...")

    try:
        with sr.Microphone() as source:
            recognizer.adjust_for_ambient_noise(
                source,
                duration=1
            )

        print("JARVIS: I am listening for Jarvis.")
        return True

    except Exception as e:
        print("Microphone calibration error:", e)
        speak("Sir, I could not access the microphone.")
        return False


def main():
    global assistant_active

    speak("Hello Sir. I am Jarvis. Your system is ready.")

    if not calibrate_microphone():
        return

    print("\n💤 JARVIS is sleeping.")
    print("🎧 Say 'Jarvis' to activate me.")

    while True:

        # ==========================================
        # BACKGROUND / SLEEP MODE
        # ==========================================
        if not assistant_active:

            print("\n🎧 Waiting for wake word: Jarvis...")

            heard = listen(
                timeout=None,
                phrase_time_limit=4
            )

            if not heard:
                continue

            # Ignore everything until "Jarvis" is heard.
            if WAKE_WORD not in heard:
                continue

            # Support both:
            #   "Jarvis"
            #   "Jarvis open Google"
            command = heard.replace(WAKE_WORD, "", 1).strip()

            assistant_active = True
            speak("Yes Sir. I am listening.")

            if command:
                handle_command(command)
                assistant_active = False
                print("💤 JARVIS is sleeping. Say 'Jarvis' to wake me.")
                continue

            # Only "Jarvis" was spoken, so wait for the command.
            command = listen(
                timeout=6,
                phrase_time_limit=8
            )

            if command:
                handle_command(command)

            # After every command, return to background mode.
            assistant_active = False
            print("💤 JARVIS is sleeping. Say 'Jarvis' to wake me.")
            continue

        # Safety fallback.
        assistant_active = False


if __name__ == "__main__":
    try:
        main()

    except KeyboardInterrupt:
        print("\nJARVIS stopped.")

    except Exception as e:
        print("\nJARVIS ERROR:", e)
        input("Press Enter to close...")
