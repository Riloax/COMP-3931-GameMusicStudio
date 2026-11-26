import time
import numpy as np
import soundfile as sf
import sounddevice as sd

from states import apply_state


def load_audio(path):
    data, sr = sf.read(path)
    if data.ndim == 1:
        data = data[:, None]
    return data, sr


def play_audio(audio, sr):
    sd.play(audio, sr)
    try:
        while sd.get_stream().active:
            time.sleep(0.1)
    except KeyboardInterrupt:
        sd.stop()
        print("Stopped.")

def build_timeline(audio, sr, state_names, amount=1.0, crossfade=0.5):
    n = len(audio)
    slots= len(state_names)
    seg_len = n // slots

    processed = {}
    for name in set(state_names):
        processed[name] = apply_state(audio, sr, name, amount)

    weights = np.zeros((slots, n))
    for i in range(slots):
        start = i * seg_len
        end = n if i == slots - 1 else (i + 1) * seg_len
        weights[i, start:end] = 1.0

    half = int(crossfade * sr) // 2
    ramp = np.linspace(0.0, 1.0, 2 * half)
    for i in range(1, slots):
        b = i * seg_len
        weights[i - 1, b - half:b + half] = 1.0 - ramp
        weights[i, b - half:b + half] = ramp


    out = np.zeros_like(audio)
    for i, name in enumerate(state_names):
        out += processed[name] * weights[i][:, None]

    return out

