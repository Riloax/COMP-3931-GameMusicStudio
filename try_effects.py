from player import load_audio, play_audio
from effects import low_pass, echo, reverb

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

print("Playing original audio...")
play_audio(unch, sr)

print("Playing low pass audio...")
play_audio(low_pass(unch, sr, cutoff=800), sr)

print("Playing echo audio...")
play_audio(echo(unch, sr, delay=0.3, decay=0.5), sr)

#print("Playing echo-low pass audio...")
#play_audio(echo(low_pass(rdr2, sr, cutoff=800), sr), sr)

print("Playing reverb-processed audio...")
play_audio(reverb(unch, sr, "impulses/Large Long Echo Hall.wav"), sr)
