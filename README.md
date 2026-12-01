# Blink Detector

Detects eye blinks through your webcam and sends a keypress of your choice. Everything runs locally: no cloud, no account, no data leaves your PC.

It uses MediaPipe Face Mesh to track your eyes and computes the **Eye Aspect Ratio (EAR)**. When the EAR drops below a threshold, the eye is considered closed and the configured key is pressed.

## Requirements

- Windows (`pydirectinput` only works on Windows)
- **Python 3.12**
- A webcam

## Installation

```bash
git clone <repo-url>
cd blink-detector

python -m venv venv
venv\Scripts\activate

pip install opencv-python numpy mediapipe pydirectinput
```

## Usage

```bash
python main.py
```

Look at the camera and blink. The program presses the key set in `config.json` while your eyes are closed.

> Games and some apps ignore simulated input unless the window is focused. If the key doesn't register, click the target window first, or run the terminal as administrator.

## Configuration

Edit `config.json` before launching:

```json
{
    "SOGLIA": 0.20,
    "ERROR_FIX": 0.05,
    "KEY": "space"
}
```

| Key | Description | Default |
|-----|-------------|---------|
| `SOGLIA` | EAR threshold. Below this value the eye counts as closed. | `0.20` |
| `ERROR_FIX` | Tolerance applied to the threshold to avoid flickering from small measurement noise. | `0.05` |
| `KEY` | Key to press. Uses `pydirectinput` key names (`space`, `w`, `enter`, `shift`...). | `space` |

### Tuning tips

- **Blinks not detected:** raise `SOGLIA` (e.g. `0.22`–`0.25`).
- **Key pressed when eyes are open:** lower `SOGLIA` (e.g. `0.17`–`0.19`).
- **Key flickering on and off:** raise `ERROR_FIX`.
- Good lighting and a camera at eye level give much more stable results.

## Troubleshooting

| Problem | Fix |
|---------|-----|
| `mediapipe` fails to install | Make sure you are on Python 3.12 (check with `python --version`). |
| Black or wrong camera | Close other apps using the webcam, or change the camera index in the code. |
| Key does nothing | Focus the target window, or run as administrator. |

## Dependencies

`opencv-python`, `numpy`, `mediapipe`, `pydirectinput`
