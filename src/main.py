"""
iRacing Corner Callout - Main Entry Point

Announces corner names/numbers via text-to-speech while driving in iRacing.
"""

import sys
import time
import yaml
from pathlib import Path

from telemetry import IRacingTelemetry
from callout import CornerCallout


def load_config() -> dict:
    """Load configuration from config.yaml."""
    config_path = Path(__file__).parent.parent / "config.yaml"
    with open(config_path, "r") as f:
        return yaml.safe_load(f)


def load_track_data(track_id: str, tracks_dir: Path) -> dict | None:
    """Load corner data for the specified track."""
    # Map iRacing track IDs to our YAML files
    track_files = {
        "nurburgring+nordschleife": "nurburgring_nordschleife.yaml",
        "nurburgring combined": "nurburgring_nordschleife.yaml",
        "nurburgring-nordschleife": "nurburgring_nordschleife.yaml",
    }
    
    track_id_lower = track_id.lower()
    
    # Check for exact match or partial match
    filename = None
    for key, value in track_files.items():
        if key in track_id_lower or track_id_lower in key:
            filename = value
            break
    
    if not filename:
        return None
    
    track_path = tracks_dir / filename
    if not track_path.exists():
        return None
    
    with open(track_path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def main():
    """Main application loop."""
    print("=" * 50)
    print("iRacing Corner Callout")
    print("=" * 50)
    
    # Load configuration
    config = load_config()
    tracks_dir = Path(__file__).parent.parent / config["tracks_directory"]
    
    # Initialize components
    telemetry = IRacingTelemetry()
    callout = CornerCallout(config["voice"])
    
    print("\nWaiting for iRacing connection...")
    
    track_data = None
    current_track = None
    last_callout_pos = -1
    last_callout_time = 0
    cooldown = config["callout"]["cooldown"]
    announce_distance = config["callout"]["announce_distance"]
    use_names = config["callout"]["use_names"]
    
    try:
        while True:
            if not telemetry.is_connected():
                if telemetry.connect():
                    print("Connected to iRacing!")
                else:
                    time.sleep(1)
                    continue
            
            # Update telemetry data
            telemetry.update()
            
            # Check if track changed
            track_name = telemetry.get_track_name()
            if track_name and track_name != current_track:
                current_track = track_name
                print(f"\nTrack detected: {track_name}")
                track_data = load_track_data(track_name, tracks_dir)
                if track_data:
                    print(f"Loaded {len(track_data['corners'])} corners")
                    last_callout_pos = -1
                else:
                    print("No corner data available for this track")
            
            # Process corners if we have track data
            if track_data:
                lap_dist_pct = telemetry.get_lap_distance_pct()
                track_length = telemetry.get_track_length()
                
                if lap_dist_pct is not None and track_length:
                    current_pos = lap_dist_pct * track_length
                    current_time = time.time()
                    
                    for corner in track_data["corners"]:
                        corner_pos = corner["position"]
                        trigger_pos = corner_pos - announce_distance
                        
                        # Handle wrap-around at start/finish
                        if trigger_pos < 0:
                            trigger_pos += track_length
                        
                        # Check if we should announce this corner
                        if (trigger_pos <= current_pos < corner_pos and 
                            corner_pos != last_callout_pos and
                            current_time - last_callout_time >= cooldown):
                            
                            # Announce corner
                            text = corner["name"] if use_names else f"Corner {corner['number']}"
                            callout.speak(text)
                            print(f"  -> {text}")
                            
                            last_callout_pos = corner_pos
                            last_callout_time = current_time
            
            time.sleep(0.05)  # 20 Hz update rate
            
    except KeyboardInterrupt:
        print("\n\nShutting down...")
    finally:
        telemetry.disconnect()


if __name__ == "__main__":
    main()
