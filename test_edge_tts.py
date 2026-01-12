import edge_tts
import asyncio
import tempfile
import os
import sounddevice as sd
import soundfile as sf

async def speak(text):
    voice = "de-DE-KatjaNeural"
    
    with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as f:
        temp_path = f.name
    
    communicate = edge_tts.Communicate(text, voice)
    await communicate.save(temp_path)
    
    data, samplerate = sf.read(temp_path)
    sd.play(data, samplerate)
    sd.wait()
    
    os.unlink(temp_path)

async def main():
    corners = [
        "Hatzenbach",
        "Flugplatz", 
        "Aremberg",
        "Caracciola-Karussell",
        "Brünnchen",
        "Pflanzgarten",
        "Schwalbenschwanz",
    ]
    
    print("Testing German voice...\n")
    
    for corner in corners:
        print(f"  Calling: {corner}")
        await speak(corner)

asyncio.run(main())
