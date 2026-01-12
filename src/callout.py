"""
Corner Callout Module

Handles text-to-speech announcements for corner names using Microsoft Edge TTS.
"""

import asyncio
import tempfile
import os
import threading

import edge_tts
import sounddevice as sd
import soundfile as sf


class CornerCallout:
    """Text-to-speech corner announcer using Edge TTS."""
    
    def __init__(self, voice_config: dict):
        self._voice = voice_config.get("name", "de-DE-KatjaNeural")
        self._rate = voice_config.get("rate", "+0%")
        self._volume = voice_config.get("volume", "+0%")
        self._lock = threading.Lock()
    
    def speak(self, text: str):
        """Speak the given text asynchronously."""
        thread = threading.Thread(target=self._speak_sync, args=(text,))
        thread.daemon = True
        thread.start()
    
    def _speak_sync(self, text: str):
        """Internal synchronous speak method."""
        with self._lock:
            asyncio.run(self._speak_async(text))
    
    async def _speak_async(self, text: str):
        """Generate and play TTS audio."""
        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as f:
            temp_path = f.name
        
        try:
            communicate = edge_tts.Communicate(
                text, 
                self._voice,
                rate=self._rate,
                volume=self._volume
            )
            await communicate.save(temp_path)
            
            data, samplerate = sf.read(temp_path)
            sd.play(data, samplerate)
            sd.wait()
        finally:
            if os.path.exists(temp_path):
                os.unlink(temp_path)
    
    def set_voice(self, voice: str):
        """Set the TTS voice."""
        self._voice = voice
    
    def set_rate(self, rate: str):
        """Set speech rate (e.g., '+10%', '-20%')."""
        self._rate = rate
    
    def set_volume(self, volume: str):
        """Set volume (e.g., '+10%', '-20%')."""
        self._volume = volume
