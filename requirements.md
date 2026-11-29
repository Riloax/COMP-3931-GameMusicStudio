# Requirements

Game Music Atmosphere Studio is a Python desktop app. It was developed and tested on Windows with Python 3.13.

## System

- Windows 10/11 (tested). macOS and Linux should also work, but have not been tested.
- Python 3.13
- Speakers or headphones (the app plays audio through the default output device)

## Python packages

| Package | Version | Used for |
|---|---|---|
| numpy | 2.5.4 | Audio arrays and all sample-level math |
| scipy | 1.18.1 | FIR filter design (`firwin`), FFT convolution (`fftconvolve`), resampling (`resample_poly`) |
| soundfile | 0.14.0 | Reading WAV files (music tracks and impulse responses) |
| sounddevice | 0.5.6 | Playing audio |
| PyQt6 | 6.12.0 | User interface |

## Installation

From the project folder:

```
py -3.13 -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

`requirements.txt` lists the same packages and versions as the table above.

On macOS / Linux, use `python3.13 -m venv .venv` and `source .venv/bin/activate` instead.

## Running

From the project folder, with the virtual environment active:

```
python app.py
```

The app must be started from the project folder, because it loads files from the relative paths `tracks/` and `impulses/`.

## Project files

```
GameMusicStudio/
├── app.py           user interface (start the app from here)
├── states.py        game states: effect chain, colour and technique list
├── effects.py       audio effects (low-pass, echo, reverb, tremolo, heartbeat,
│                    chorus, downsample, bit crush, fade, mix)
├── player.py        audio loading, playback and timeline building
├── tracks/          game music excerpts (WAV)
├── impulses/        impulse response for the reverb (WAV)
├── try_effects.py   test script: listen to single effects
└── try_states.py    test script: listen to each game state
```

## Audio files

- Music excerpts in `tracks/` must be WAV files. Mono and stereo both work. Every `.wav` file in the folder appears in the "Select Game Track" menu.
- The reverb uses `impulses/Large Long Echo Hall.wav`. If its sample rate differs from the music, it is resampled automatically.
- The music excerpts are used for course work only. Their sources are listed in the final report.
