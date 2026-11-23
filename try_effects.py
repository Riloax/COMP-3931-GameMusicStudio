from player import load_audio, play_audio
from effects import bit_crush, downsample, fade, low_pass, echo, reverb, tremolo, heartbeat

bg3, sr = load_audio("tracks/bg3_soundtrack.wav")
witcher3, sr = load_audio("tracks/witcher3-2.wav")
cp2077, sr = load_audio("tracks/cp2077.wav")
exp33, sr = load_audio("tracks/exp33-2.wav")
rdr2, sr = load_audio("tracks/rdr.wav")
sot, sr = load_audio("tracks/sot.wav")
ac, sr = load_audio("tracks/ac.wav")
unch, sr = load_audio("tracks/unch.wav")


# Hangi efekti denemek istiyorsan onun satırının başındaki # işaretini kaldır:
# play_audio(low_pass(data, sr, cutoff=800), sr)

bg3 = bg3[: int(10 * sr)]
witcher3 = witcher3[: int(10 * sr)]
cp2077 = cp2077[: int(10 * sr)]
exp33 = exp33[: int(10 * sr)]
rdr2 = rdr2[: int(10 * sr)]
sot = sot[: int(10 * sr)]
ac = ac[: int(10 * sr)]
unch = unch[: int(10 * sr)]

print("Playing original audio...")
play_audio(fade(bg3, sr),sr)

# print("playing bit_crushed audio...")
# play_audio(bit_crush(downsample(ac, sr, factor=8), bits=8), sr)

# print("Play downloaded audio...")
# play_audio(downsample(sot, sr, factor=4), sr)

#print("Playin heartbeat audio...")
# play_audio(heartbeat(low_pass(unch, sr, cutoff=800), sr, bpm=60, depth=0.9), sr)

# print("Playing tremolo audio...")
# play_audio(tremolo(low_pass(unch, sr, cutoff=800), sr, rate=6.0, depth=0.5), sr)

#play_audio(low_pass(exp33, sr, cutoff=800), sr)
    
#print("Playing echo audio...")
#play_audio(echo(exp33, sr, delay=0.3, decay=0.5), sr)

#print("Playing echo-low pass audio...")
#play_audio(echo(low_pass(rdr2, sr, cutoff=800), sr), sr)

#print("Playing reverb-processed audio...")
#play_audio(reverb(exp33, sr, "impulses/Large Long Echo Hall.wav"), sr)
