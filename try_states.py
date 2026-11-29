from player import load_audio, play_audio
from effects import bit_crush, downsample, fade, low_pass, echo, reverb, tremolo, heartbeat, mix 
from states import cathedral, drunk, stunned, underwater, flooded_cave, low_health, flashback, original

bg3, sr = load_audio("tracks/Baldurs Gate 3.wav")
witcher3, sr = load_audio("tracks/Witcher 3.wav")
cp2077, sr = load_audio("tracks/Cyberpunk 2077.wav")
exp33, sr = load_audio("tracks/C.O. Expedition 33.wav")
rdr2, sr = load_audio("tracks/Red Dead Redemtion 2.wav")
sot, sr = load_audio("tracks/Sea of Thieves.wav")
ac, sr = load_audio("tracks/Assassins Creed.wav")
unch, sr = load_audio("tracks/Uncharted.wav")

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

# print("playing low_health audio...")
# play_audio(fade(low_health(cp2077, sr), sr), sr)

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