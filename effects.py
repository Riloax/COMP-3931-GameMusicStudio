from math import gcd

import numpy as np
import soundfile as sf
from scipy.signal import firwin, fftconvolve, resample_poly



def low_pass(audio, sr, cutoff):

    # Use firwin to create a low-pass filter with a Hamming window
    taps = firwin(1001, cutoff, fs=sr, window="hamming")

    # Apply the filter to the audio using FFT convolution
    filtered = fftconvolve(audio, taps[:, None], mode="same", axes=0)

    # Return the filtered audio
    return filtered

# ------------------------------------------------------------------------------------------

def echo(audio, sr, delay=0.3, decay=0.5, repeats=5):
    delay_samples = int(delay * sr)
    impulse_response = np.zeros(delay_samples * repeats + 1)

    for i in range(repeats + 1):
        impulse_response[i * delay_samples] = decay ** i

    out = fftconvolve(audio, impulse_response[:, None], mode="full", axes=0)
    out = out[: len(audio)]  # Trim to original length

    peak = np.max(np.abs(out))
    if peak > 0:
        out = out * (np.max(np.abs(audio)) / peak)  # Normalize to prevent clipping

    return out

# --------------------------------------------------------------------------------------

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

# -------------------------------------------------------------------------------------
def fade(audio, sr, fade_in=0.8, fade_out=0.8):
    # Create a copy of the audio to avoid modifying the original
    out = audio.copy()

    # Calculate the number of samples for fade-in and fade-out
    n_fade_in = int(fade_in * sr)
    n_fade_out = int(fade_out * sr)

    # Apply fade-in and fade-out using linear ramps
    if n_fade_in > 0:
        # Create a linear ramp for fade-in
        ramp_in = np.linspace(0.0, 1.0, n_fade_in)
        # Apply fade-in to the beginning of the audio
        out[:n_fade_in] *= ramp_in[:, None]

    # Apply fade-out
    if n_fade_out > 0:
        ramp_out = np.linspace(1.0, 0.0, n_fade_out)
        out[-n_fade_out:] *= ramp_out[:, None]

    return out

# -------------------------------------------------------------------------------------

def tremolo(audio, sr, rate=5.0, depth=0.5):
    # Create a time array for the audio signal
    t = np.arange(len(audio)) / sr

    # Low-frequency oscillator
    lfo = 0.5 * (1 + np.sin(2 * np.pi * rate * t))  

    # Calculate the gain for each sample based on the depth and LFO
    gain = 1 - depth + depth * lfo
    return audio * gain[:, None]  # Apply gain to each channel

# ---------------------------------------------------------------------------------------

def heartbeat(audio, sr, bpm=70, depth=0.5):
    t = np.arange(len(audio)) / sr
    period = 60.0 / bpm
    phase = (t % period) / period  

    def pulse(center, width):
        return np.exp(-((phase - center) / width) ** 2)

    lfo = pulse(0.1, 0.05) + 0.7 * pulse(0.3, 0.05)   
    lfo = np.clip(lfo, 0.0, 1.0)

    gain = 1 - depth + depth * lfo
    return audio * gain[:, None]

# ---------------------------------------------------------------------------------------

def downsample(audio, sr, factor=4, anti_alias=False):
    # If anti_alias is True, apply a low-pass filter before downsampling to prevent aliasing
    if anti_alias:
        audio = low_pass(audio, sr, cutoff=0.45 * sr / factor)

    # Downsample the audio by taking every nth sample
    held = audio[::factor]

    # Repeat each sample to maintain original length
    out = np.repeat(held, factor,axis=0)[:len(audio)]  

    return out

# ---------------------------------------------------------------------------------------

def bit_crush(audio, bits=8):
    levels = 2 ** (bits - 1)

    out = np.round(audio * levels) / levels

    return out

# ---------------------------------------------------------------------------------------

def mix(original, processed, amount):
    # Keep amount between 0 (no effect) and 1 (full effect)
    amount = np.clip(amount, 0.0, 1.0)

    return (1 - amount) * original + amount * processed

# ---------------------------------------------------------------------------------------

def chorus(audio, sr, rate=0.4, depth_ms=8.0, base_ms=15.0, amount=0.5):
    n = len(audio)
    t = np.arange(n) / sr

    # Delay (in samples) that slowly goes up and down over time
    delay = (base_ms + depth_ms * np.sin(2 * np.pi * rate * t)) * sr / 1000

    # For every output sample, the (fractional) position to read from
    pos = np.clip(np.arange(n) - delay, 0, n - 1)

    # Linear interpolation between the two neighboring samples
    i0 = np.floor(pos).astype(int)
    i1 = np.minimum(i0 + 1, n - 1)
    frac = (pos - i0)[:, None]
    delayed = (1 - frac) * audio[i0] + frac * audio[i1]

    # Blend the delayed copy with the original
    return (1 - amount) * audio + amount * delayed

