import sounddevice as sd
import speech_recognition as sr
import numpy as np

SAMPLE_RATE = 48000
DEVICE = 9

recognizer = sr.Recognizer()

print("===================================")
print("       JARVIS - VOICE TEST")
print("===================================")
print("5 seconds bolo...")

try:
    recording = sd.rec(
        int(SAMPLE_RATE * 5),
        samplerate=SAMPLE_RATE,
        channels=1,
        dtype="float32",
        device=DEVICE
    )
    sd.wait()

    max_level = float(np.max(np.abs(recording)))
    rms_level = float(np.sqrt(np.mean(recording ** 2)))

    print("MAX LEVEL:", max_level)
    print("RMS LEVEL:", rms_level)

    audio = np.clip(recording[:, 0], -1, 1)
    audio = (audio * 32767).astype(np.int16)

    audio_data = sr.AudioData(
        audio.tobytes(),
        SAMPLE_RATE,
        2
    )

    print("Voice ko text me convert kar raha hoon...")

    try:
        text = recognizer.recognize_google(
            audio_data,
            language="en-IN"
        )

        print("\nJARVIS HEARD:")
        print(">>>", text)

    except sr.UnknownValueError:
        print("JARVIS: Samajh nahi aaya. Clearly bolo.")

    except sr.RequestError as e:
        print("Internet/Speech service error:", e)

except Exception as e:
    print("MIC ERROR:", e)

print("\nTest complete.")