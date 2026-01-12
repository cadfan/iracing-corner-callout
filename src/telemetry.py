"""
iRacing Telemetry Module

Handles connection to iRacing and retrieval of telemetry data.
"""

import irsdk


class IRacingTelemetry:
    """Wrapper for iRacing SDK telemetry access."""
    
    def __init__(self):
        self._ir = irsdk.IRSDK()
        self._connected = False
    
    def connect(self) -> bool:
        """Attempt to connect to iRacing."""
        if self._ir.startup():
            self._connected = True
            return True
        return False
    
    def disconnect(self):
        """Disconnect from iRacing."""
        if self._connected:
            self._ir.shutdown()
            self._connected = False
    
    def is_connected(self) -> bool:
        """Check if connected to iRacing."""
        if self._connected:
            # Verify connection is still valid
            if not self._ir.is_connected:
                self._connected = False
        return self._connected
    
    def update(self) -> bool:
        """Update telemetry data. Call this each frame."""
        if self._connected:
            return self._ir.freeze_var_buffer_latest()
        return False
    
    def get_track_name(self) -> str | None:
        """Get the current track name."""
        if self._connected:
            return self._ir["WeekendInfo"]["TrackDisplayName"]
        return None
    
    def get_track_length(self) -> float | None:
        """Get track length in meters."""
        if self._connected:
            # iRacing returns track length as string like "20.832 km"
            length_str = self._ir["WeekendInfo"]["TrackLength"]
            if length_str:
                # Parse the length value
                parts = length_str.split()
                if len(parts) >= 1:
                    value = float(parts[0])
                    # Convert km to meters if needed
                    if len(parts) > 1 and "km" in parts[1].lower():
                        value *= 1000
                    return value
        return None
    
    def get_lap_distance_pct(self) -> float | None:
        """Get current lap distance as percentage (0.0 to 1.0)."""
        if self._connected:
            return self._ir["LapDistPct"]
        return None
    
    def get_speed(self) -> float | None:
        """Get current speed in m/s."""
        if self._connected:
            return self._ir["Speed"]
        return None
    
    def get_gear(self) -> int | None:
        """Get current gear (-1=reverse, 0=neutral, 1-6=forward)."""
        if self._connected:
            return self._ir["Gear"]
        return None
