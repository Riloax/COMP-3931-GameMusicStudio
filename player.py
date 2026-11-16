import time
import soundfile as sf
import sounddevice as sd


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