import time
from core.listener import listen
from core.assistant import process_command

def run_jarvis():
    print("Jarvis started...")

    while True:
        command = listen()

        if command:
            should_continue = process_command(command)

            if not should_continue:
                break

        time.sleep(1)   # 👈 prevents fast looping

if __name__ == "__main__":
    run_jarvis()