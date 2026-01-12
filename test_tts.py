"""
Quick test to verify text-to-speech is working.
Run this without iRacing to test audio output.
"""

import pyttsx3


def speak(text):
    """Create fresh engine for each call to avoid blocking."""
    engine = pyttsx3.init()
    engine.setProperty("rate", 175)
    engine.setProperty("volume", 1.0)
    engine.say(text)
    engine.runAndWait()
    engine.stop()


def main():
    print("Initializing TTS test...")
    
    corners = [
        "Hatzenbach",
        "Flugplatz", 
        "Aremberg",
        "Caracciola Karussell",
        "Brunnchen",
        "Pflanzgarten",
        "Schwalbenschwanz",
    ]
    
    print("Testing corner callouts...\n")
    
    for corner in corners:
        print(f"  Calling: {corner}")
        speak(corner)
    
    print("\nTTS test complete!")


if __name__ == "__main__":
    main()
