import sounddevice as sd
import soundfile as sf
import speech_recognition as sr
import tempfile

def listen():
    fs = 44100
    seconds = 5

    print("Listening...")

    try:
        # Record audio
        recording = sd.rec(int(seconds * fs), samplerate=fs, channels=1)
        sd.wait()

        # Save as proper WAV using soundfile
        temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".wav")
        sf.write(temp_file.name, recording, fs, subtype='PCM_16')

        # Recognize speech
        r = sr.Recognizer()
        with sr.AudioFile(temp_file.name) as source:
            audio = r.record(source)

        command = r.recognize_google(audio)
        print("You said:", command)

        return command.lower()

    except Exception as e:
        print("Error:", e)
        return ""

        