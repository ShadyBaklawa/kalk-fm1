#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
"""The Listen page's sound: five demos from the firmware source run on this computer (tests/run_host.sh), as MP3
(ffmpeg, 160 kbit/s) and a waveform strip each, into web/site/audio/. The page itself is web/site/index.html; the
Pages job in .github/workflows/release.yml publishes it with the test installer at /test/.

  python3 tools/make_listen.py
"""
import shutil
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from kalk_art import LANES, DARK  # noqa: E402
PANEL = (16, 16, 16)

DEMOS = ["showcase", "kits", "torsion", "xfxglitch", "glitch"]
OUT = ROOT / "web/site/audio"
OUT.mkdir(parents=True, exist_ok=True)
if not shutil.which("ffmpeg"):
    sys.exit("make_listen.py needs ffmpeg")

for name in DEMOS:
    subprocess.run(["sh", "tests/run_host.sh", f"tests/scripts/{name}.txt"], cwd=ROOT, check=True,
                   stdout=subprocess.DEVNULL)
    wav = ROOT / "build/host/kalk.wav"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(wav), "-codec:a", "libmp3lame", "-b:a", "160k",
                    str(OUT / f"{name}.mp3")], check=True)
    w = wave.open(str(wav))
    pcm = np.frombuffer(w.readframes(w.getnframes()), dtype="<i2").reshape(-1, w.getnchannels())
    mono = pcm.astype(np.float32).mean(axis=1)
    W, H = 1200, 120
    im = Image.new("RGB", (W, H), PANEL)
    d = ImageDraw.Draw(im)
    d.line([0, H // 2, W, H // 2], fill=DARK)
    peak = max(1.0, float(np.abs(mono).max()))
    for x in range(W):
        part = mono[x * len(mono) // W:(x + 1) * len(mono) // W]
        lo, hi = float(part.min()) / peak, float(part.max()) / peak
        d.line([x, H / 2 - hi * (H / 2 - 4), x, H / 2 - lo * (H / 2 - 4)], fill=LANES[(x * 5) // W])
    im.save(OUT / f"{name}.png", optimize=True)
    print(name, (OUT / f"{name}.mp3").stat().st_size // 1024, "KB")
