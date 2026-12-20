"""Generate the small test sounds and icon used by the test suite.

Everything here is synthesized from scratch (no downloaded audio), so the
fixtures carry no third-party rights. Run from the repository root:

    python tests/make_fixtures.py

Needs: numpy, Pillow, and ffmpeg on PATH (for the .mp3 fixture).
"""
import os, shutil, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fixtures")
SR = 44100
os.makedirs(OUT, exist_ok=True)


def write_wav(path, x):
    x = np.clip(x, -1, 1)
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((x * 32767).astype("<i2").tobytes())


rng = np.random.default_rng(7)
t = lambda sec: np.arange(int(SR * sec)) / SR

# "Applause": bursts of filtered noise, 2.0 s
n = rng.standard_normal(int(SR * 2.0))
env = np.convolve(np.abs(rng.standard_normal(n.size)) > 2.2, np.ones(400) / 40, "same")
applause = n * np.clip(env, 0, 1) * 0.5
write_wav(os.path.join(OUT, "Applause_sound.wav"), applause)

# "Bell": decaying partials, 1.5 s
tt = t(1.5)
bell = sum(a * np.sin(2 * np.pi * f * tt) for f, a in [(880, .6), (1760, .25), (2640, .12)])
write_wav(os.path.join(OUT, "bell.wav"), bell * np.exp(-3 * tt) * 0.6)

# "Drum roll": fast noise hits with a crescendo, 1.8 s, encoded to mp3
tt = t(1.8)
roll = rng.standard_normal(tt.size) * (0.5 + 0.5 * np.sin(2 * np.pi * 18 * tt) ** 8) * (0.2 + 0.6 * tt / tt[-1])
tmp = os.path.join(OUT, "_roll.wav")
write_wav(tmp, roll * 0.6)
if shutil.which("ffmpeg"):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp, "-b:a", "128k",
                    os.path.join(OUT, "drum-roll.mp3")], check=True)
else:
    print("ffmpeg not found: drum-roll.mp3 not created")
os.remove(tmp)

# Icon: a simple speaker glyph, 128x128 PNG
img = Image.new("RGBA", (128, 128), (40, 90, 200, 255))
d = ImageDraw.Draw(img)
d.polygon([(28, 52), (48, 52), (72, 30), (72, 98), (48, 76), (28, 76)], fill="white")
for r in (18, 32):
    d.arc([72 - r, 64 - r, 72 + r, 64 + r], -45, 45, fill="white", width=6)
img.save(os.path.join(OUT, "icon.png"))

print("fixtures written to", OUT)
