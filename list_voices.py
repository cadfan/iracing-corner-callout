import pyttsx3

engine = pyttsx3.init()
voices = engine.getProperty('voices')

print("Available voices:\n")
for i, voice in enumerate(voices):
    print(f"{i}: {voice.name}")
    print(f"   ID: {voice.id}\n")
