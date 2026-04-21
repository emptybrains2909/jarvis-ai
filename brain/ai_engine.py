from google import genai
import time

client = genai.Client(api_key="AIzaSyDP4I3rFFHxZ4o2LUOUY81y38pvjUbjD0w")

MODEL_NAME = "models/gemini-2.5-flash"


# 🔴 1. FIRST define fallback
def fallback_response(prompt):
    prompt = prompt.lower()

    if "capital of india" in prompt:
        return "The capital of India is New Delhi."

    elif "ai" in prompt:
        return "Artificial Intelligence is the simulation of human intelligence in machines."

    elif "hello" in prompt:
        return "Hello! I am Jarvis."

    else:
        return "I am currently offline mode. Please try again later."


# 🔴 2. THEN AI function
def ask_ai(prompt):

    for attempt in range(2):
        try:
            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=prompt
            )
            return response.text

        except Exception as e:
            print("AI Error:", e)
            time.sleep(1)

    return fallback_response(prompt)