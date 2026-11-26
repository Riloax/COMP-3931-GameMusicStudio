from player import load_audio, play_audio
from effects import bit_crush, downsample, fade, low_pass, echo, reverb, tremolo, heartbeat, mix 
from states import cathedral, drunk, stunned, underwater, flooded_cave, low_health, flashback, original

bg3, sr = load_audio("tracks/bg3_soundtrack.wav")
witcher3, sr = load_audio("tracks/witcher3-2.wav")
cp2077, sr = load_audio("tracks/cp2077.wav")
exp33, sr = load_audio("tracks/exp33-2.wav")
rdr2, sr = load_audio("tracks/rdr.wav")
sot, sr = load_audio("tracks/sot.wav")
ac, sr = load_audio("tracks/ac.wav")
unch, sr = load_audio("tracks/unch.wav")

bg3 = bg3[: int(10 * sr)]
witcher3 = witcher3[: int(10 * sr)]
cp2077 = cp2077[: int(10 * sr)]
exp33 = exp33[: int(10 * sr)]
rdr2 = rdr2[: int(10 * sr)]
sot = sot[: int(10 * sr)]
ac = ac[: int(10 * sr)]
unch = unch[: int(10 * sr)]

# print("Playing original audio...")
# play_audio(fade(cp2077, sr),sr)

# print("playing underwater audio...")
# play_audio(fade(underwater(cp2077, sr), sr), sr)

print("playing low_health audio...")
play_audio(fade(low_health(cp2077, sr), sr), sr)

# print("playing flashback audio...")
# play_audio(fade(flashback(cp2077, sr), sr), sr)

# print("playing flooded_cave audio...")
# play_audio(fade(flooded_cave(cp2077, sr), sr), sr)

# print("playing cathedral audio...")
# play_audio(fade(cathedral(cp2077, sr), sr), sr)

# print("playing drunk audio...")
# play_audio(fade(drunk(cp2077, sr), sr), sr)

# print("playing stunned audio...")
# play_audio(fade(stunned (rdr2, sr), sr), sr)