# iRacing Corner Callout

A simple application that announces corner names or numbers via text-to-speech while driving in iRacing.

## Supported Tracks

- Nürburgring Nordschleife

## Requirements

- Windows 10/11
- Python 3.8+
- iRacing (must be running)

## Installation

1. Clone this repository:
   ```powershell
   git clone https://github.com/cadfan/iracing-corner-callout.git
   cd iracing-corner-callout
   ```

2. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```

## Usage

1. Start iRacing and load into a session on a supported track
2. Run the application:
   ```powershell
   python src/main.py
   ```

3. The app will automatically detect the track and announce corners as you approach them

## Configuration

Edit `config.yaml` to customize:
- Voice settings (rate, volume)
- Callout timing (how far before the corner to announce)
- Whether to use corner names or numbers

## Adding New Tracks

Create a YAML file in the `tracks/` directory with corner positions. See `tracks/nurburgring_nordschleife.yaml` for an example.

## License

MIT License - see LICENSE file for details
