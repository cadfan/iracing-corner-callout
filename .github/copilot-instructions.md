# Copilot Instructions for iRacing Corner Callout

These notes help an AI coding agent be productive quickly in this repository.

- **Big picture:** this is a small Python app that reads iRacing telemetry, maps lap position to corner definitions stored in `tracks/` YAML files, and speaks corner names using `pyttsx3`.

- **Main flow:** see [src/main.py](src/main.py)
  - `load_config()` reads `config.yaml` (keys: `voice`, `callout`, `tracks_directory`).
  - `IRacingTelemetry` from [src/telemetry.py](src/telemetry.py) provides connection, `update()`, `get_track_name()`, `get_lap_distance_pct()`, and `get_track_length()`.
  - `CornerCallout` in [src/callout.py](src/callout.py) encapsulates TTS; `speak()` runs TTS asynchronously with a lock.
  - `load_track_data()` in `main.py` maps iRacing track names (lowercased) to YAML files in `tracks/`.

- **Tracks format:** see [tracks/nurburgring_nordschleife.yaml](tracks/nurburgring_nordschleife.yaml)
  - Top-level `track` with `name` and `length` (meters), and `corners` list of objects with `number`, `name`, and `position` (meters from S/F line).
  - The app computes a `trigger_pos = corner.position - announce_distance` and handles wrap-around by adding `track_length` when negative.

- **Config-driven behavior:** use `config.yaml` to tune voice `rate`/`volume`, `callout.announce_distance`, `callout.use_names`, and `callout.cooldown`.

- **Dependencies & run commands:**
  - Install via: `pip install -r requirements.txt` (see `requirements.txt` for `pyirsdk`, `pyttsx3`, `PyYAML`).
  - Run locally with iRacing active: `python src/main.py` (see README for Powershell snippet).

- **Project-specific patterns and pitfalls:**
  - Track name matching is implemented with a small mapping in `load_track_data()`; add new keys there when adding track files.
  - `get_track_length()` parses strings like "20.832 km" — if a track YAML includes `track.length`, prefer using that value for accuracy.
  - Telemetry methods rely on `irsdk.IRSDK()`; for offline testing stub or monkeypatch `IRacingTelemetry.connect()/update()` and `get_*` methods.
  - TTS is non-blocking (thread + lock). Avoid calling `pyttsx3` methods directly from the main loop.
  - Main loop runs at ~20 Hz (`time.sleep(0.05)`); changes to sleep or callout logic affect responsiveness and CPU usage.

- **When editing track files:** keep `position` values in meters and preserve the `corners` array ordering is not required but helpful; the app iterates all corners each frame.

- **Editing guidance for AI agents:**
  - Small, focused changes only — respect the single-purpose modules: telemetry, callout, main.
  - If adding track detection improvements, update `load_track_data()` and include tests or a dev-only stub in `src/telemetry.py`.
  - For new features that touch runtime behavior (announce timing, TTS), update `config.yaml` defaults and document in `README.md`.

If anything above is unclear or you want additional examples (mock telemetry for tests, a CI command, or expanded track-file conventions), say which area to expand.
