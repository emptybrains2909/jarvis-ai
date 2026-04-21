from google import genai

client = genai.Client(api_key="AIzaSyDP4I3rFFHxZ4o2LUOUY81y38pvjUbjD0w")

models = client.models.list()

for m in models:
    print(m.name)