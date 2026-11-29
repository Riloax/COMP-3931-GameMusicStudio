from effects import (chorus, low_pass,
                    echo, reverb, 
                    tremolo, heartbeat,
                    bit_crush, downsample, fade, mix)



IR = "impulses/Large Long Echo Hall.wav"

def original (audio, sr):
    return audio

def cathedral(audio,sr):
    wet = reverb(audio, sr, IR)
    # wet = low_pass(wet, sr, cutoff=5000)
    return wet

def drunk(audio, sr):
    wet = low_pass(audio, sr, cutoff=4000)
    wet = chorus(wet, sr, rate=0.4, depth_ms=14.0, amount=0.7)
    wet = tremolo(wet, sr, rate=0.3, depth=0.25)
    return wet

def underwater(audio, sr):
    wet = low_pass(audio, sr, cutoff=800)
    wet = tremolo(wet, sr, rate=3.0, depth=0.5)
    return wet

def flooded_cave(audio, sr):
    wet = reverb(audio, sr, IR)
    wet = low_pass(wet, sr, cutoff=800)
    return wet

def low_health(audio, sr):
    wet = low_pass(audio, sr, cutoff=800)
    wet = downsample(wet, sr, factor=2, anti_alias=False)
    wet = bit_crush(wet, bits=8)
    wet = heartbeat(wet, sr, bpm=60, depth=0.5)
    return wet

def flashback(audio, sr):
    wet = downsample(audio, sr, factor=4, anti_alias=True)
    wet = bit_crush(wet, bits=8)
    return wet

def stunned(audio, sr):
    wet = low_pass(audio, sr, cutoff=650)
    wet = echo(wet, sr, delay=0.12, decay=0.6)
    wet = chorus(wet, sr, rate=0.2, depth_ms=8.0, amount=0.7)
    return wet

STATES = {
    "Original": {
        "color" : "#9aa0a6",
        "chain" : original,
        "techniques" : ["None (Original)"]
    },
    "Cathedral": {
        "color" : "#d9a944",
        "chain" : cathedral,
        "techniques" : ["Reverb"]
    },
    "Drunk": {
        "color" : "#a66be0",
        "chain" : drunk,
        "techniques" : ["Low Pass", "Chorus", "Tremolo"]
    },
    "Underwater": {
        "color" : "#2cb7c9",
        "chain" : underwater,
        "techniques" : ["Low Pass", "Tremolo"]
    },
    "Flooded Cave": {
        "color" : "#3f7fd6",
        "chain" : flooded_cave,
        "techniques" : ["Reverb", "Low Pass"]
    },
    "Low Health": {
        "color" : "#e04848",
        "chain" : low_health,
        "techniques" : ["Low Pass", "Downsample", "Bit Crush", "Heartbeat"]
    },
    "Flashback": {
        "color" : "#c4956a",
        "chain" : flashback,
        "techniques" : ["Downsample", "Bit Crush"]
    },
    "Stunned": {
        "color" : "#d8dde6",
        "chain" : stunned,
        "techniques" : ["Low Pass", "Echo", "Chorus"]
    }
}

def apply_state(audio, sr, state_name, amount=1.0):
    chain = STATES[state_name]["chain"]
    processed_audio = chain(audio, sr)
    return mix(audio, processed_audio, amount)