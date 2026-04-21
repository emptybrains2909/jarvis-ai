import os
import webbrowser

def open_app(command):
    command = command.lower()

    # 🌐 WEBSITES
    if "open youtube" in command or "youtube" in command:
        webbrowser.open("https://www.youtube.com")
        return "Opening YouTube"

    elif "open google" in command or "google" in command:
        webbrowser.open("https://www.google.com")
        return "Opening Google"

    elif "open instagram" in command:
        webbrowser.open("https://www.instagram.com")
        return "Opening Instagram"

    # 🖥️ APPS
    elif "notepad" in command:
        os.system("notepad")
        return "Opening Notepad"

    elif "chrome" in command:
        os.startfile("C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe")
        return "Opening Chrome"

    return None