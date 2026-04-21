from core.voice_engine import speak
from core.system_control import open_app
from brain.ai_engine import ask_ai


def process_command(command):

    if "stop" in command or "exit" in command:
        speak("Goodbye sir.")
        return False

    # 🖥️ SYSTEM CONTROL MUST RUN FIRST
    system_response = open_app(command)

    if system_response:
        speak(system_response)
        return True

    # 🧠 AI ONLY IF NO SYSTEM COMMAND MATCH
    response = ask_ai(command)
    speak(response)

    return True