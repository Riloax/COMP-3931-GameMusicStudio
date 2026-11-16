from math import gcd

import numpy as np
import soundfile as sf
from scipy.signal import firwin, fftconvolve, resample_poly

from player import load_audio

def low_pass(audio, sr, cutoff):

    # Use firwin to create a low-pass filter with a Hamming window
    taps = firwin(1001, cutoff, fs=sr, window="hamming")

    # Apply the filter to the audio using FFT convolution
    filtered = fftconvolve(audio, taps[:, None], mode="same", axes=0)

    # Return the filtered audio
    return filtered


def echo(audio, sr, delay=0.3, decay=0.5, repeats=5):
    delay_samples = int(delay * sr)
    impulse_response = np.zeros(delay_samples * repeats + 1)

    for i in range(repeats + 1):
        impulse_response[i * delay_samples] = decay ** i

    out = fftconvolve(audio, impulse_response[:, None], mode="full", axes=0)
    out = out[: len(audio)]  # Trim to original length

    peak = np.max(np.abs(out))
    return out / peak if peak > 0 else out  # Normalize to prevent clipping

def reverb(audio, sr, impulse_path):
    ir, ir_sr = sf.read(impulse_path)
    if ir.ndim > 1:
        ir = ir.mean(axis=1)  # Convert to mono if necessary

    if ir_sr != sr:
        g = gcd(int(sr), int(ir_sr))
        ir = resample_poly(ir, int(sr) // g, int(ir_sr) // g)

    out = fftconvolve(audio, ir[:, None], mode="full", axes=0)[:len(audio)]

    peak_out = np.max(np.abs(out))
    if peak_out > 0:
        out = out * (np.max(np.abs(audio)) / peak_out)  # Normalize to prevent clipping

    return out