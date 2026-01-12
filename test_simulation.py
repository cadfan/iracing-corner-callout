"""
Simulation mode - test corner callouts without iRacing.

Usage:
    python test_simulation.py              # Normal speed (about 8 min lap)
    python test_simulation.py --fast       # Fast mode (30 second lap)
    python test_simulation.py --instant    # Instant mode (no delays)
"""

import sys
import time
import asyncio
import tempfile
import os
import yaml
from pathlib import Path

import edge_tts
import sounddevice as sd
import soundfile as sf


async def speak(text):
    """Generate and play TTS audio."""
    voice = "de-DE-KatjaNeural"
    
    with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as f:
        temp_path = f.name
    
    try:
        communicate = edge_tts.Communicate(text, voice)
        await communicate.save(temp_path)
        
        data, samplerate = sf.read(temp_path)
        sd.play(data, samplerate)
        sd.wait()
    finally:
        if os.path.exists(temp_path):
            os.unlink(temp_path)


def load_track_data():
    """Load Nordschleife corner data."""
    track_path = Path(__file__).parent / "tracks" / "nurburgring_nordschleife.yaml"
    with open(track_path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def main():
    fast_mode = "--fast" in sys.argv
    instant_mode = "--instant" in sys.argv
    
    track_data = load_track_data()
    track_length = track_data["track"]["length"]
    corners = track_data["corners"]
    
    print("=" * 50)
    print("iRacing Corner Callout - SIMULATION MODE")
    print("=" * 50)
    print(f"\nTrack: {track_data['track']['name']}")
    print(f"Length: {track_length / 1000:.2f} km")
    print(f"Corners: {len(corners)}")
    
    if instant_mode:
        print("\nMode: INSTANT (no delays)")
        speed = None
    elif fast_mode:
        print("\nMode: FAST (30 second lap)")
        speed = track_length / 30
    else:
        print("\nMode: REALISTIC (~8 minute lap)")
        speed = 44.4
    
    print("\nPress Ctrl+C to stop\n")
    print("-" * 50)
    
    try:
        for idx, corner in enumerate(corners):
            name = corner["name"]
            num = corner["number"]
            corner_pos = corner["position"]
            
            print(f"[{corner_pos/1000:.2f} km] Corner {num}: {name}")
            asyncio.run(speak(name))
            
            if not instant_mode and idx < len(corners) - 1:
                next_pos = corners[idx + 1]["position"]
                distance = next_pos - corner_pos
                delay = distance / speed
                time.sleep(delay)
                
    except KeyboardInterrupt:
        print("\n\nSimulation stopped.")
    
    print("-" * 50)
    print("LAP COMPLETE!")


if __name__ == "__main__":
    main()
