#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
"""KALK's 8 starter kits as cards, for the README: docs/showcase/kalk-kits.png. Each card: the kit's name, its
slice as the screen shows it, its five sounds in their lanes' colours, 3 s of it playing the demo (the scope) and its
spectrum. All from the firmware source run on this computer (tests/scripts/kits.txt: SEL + SAVE on each empty slot,
four seconds of play each).

  python3 tools/make_kits.py
"""
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from kalk_art import Font, LANES, LIME, GREY, DARK, OFF  # noqa: E402

# README's kit table: slot, name, KICK SNARE HAT TIE POD
KITS = [("CLASSIC", "SYN 1", "SYN 2", "SYN 1", "SYN 3", "SYN 1"),
        ("909", "K909", "CLAP9", "HAT909", "STAB", "COWDRK"),
        ("DARK", "TAPEKIK", "DRKCLAP", "DRKHAT", "REESE", "CLICK"),
        ("RUMBLE", "RUMBLE", "SN909", "TICK", "SUBTONE", "RATCHT"),
        ("INDUSTR", "INDKIK", "METLSN", "SIZZLE", "METALT", "SCRATCH"),
        ("ACID", "DISTKIK", "DISTSN", "RIDE", "ACIDPL", "LASER"),
        ("GLITCH", "GLTCHKK", "GLTCHSN", "GLTCHHT", "GLTCHTN", "GLTCH1"),
        ("LO-FI", "BOXKIK", "STATIC", "BITHAT", "FMBELL2", "DATA")]

for old in (ROOT / "build/host").glob("kalk-*.png"):
    old.unlink()
subprocess.run(["sh", "tests/run_host.sh", "tests/scripts/kits.txt"], cwd=ROOT, check=True, stdout=subprocess.DEVNULL)
w = wave.open(str(ROOT / "build/host/kalk.wav"))
sr, ch = w.getframerate(), w.getnchannels()
pcm = np.frombuffer(w.readframes(w.getnframes()), dtype="<i2").reshape(-1, ch).astype(np.float32).mean(axis=1)

S, M = Font("S"), Font("L")
CW, CH, G, COLS = 420, 300, 20, 4
im = Image.new("RGB", (COLS * CW + (COLS + 1) * G, 2 * CH + 3 * G), OFF)
d = ImageDraw.Draw(im)
for k, (name, *wavs) in enumerate(KITS):
    x, y = G + (k % COLS) * (CW + G), G + (k // COLS) * (CH + G)
    d.rectangle([x, y, x + CW, y + CH], fill=(18, 18, 18), outline=DARK, width=2)
    # the slice, from the shot just after the kit loaded (the top line names it)
    shot = ROOT / f"build/host/kalk-{500 + 5000 * k}.png"
    sl = Image.open(shot).convert("RGB").crop((65, 20, 415, 370)).resize((150, 150), Image.NEAREST)
    mask = Image.new("L", (150, 150), 0)
    ImageDraw.Draw(mask).ellipse([4, 4, 145, 145], fill=255)
    im.paste(sl, (x + CW - 166, y + 14), mask)
    S.draw(im, x + 16, y + 10, f"SLOT {k + 1}", GREY)
    M.draw(im, x + 16, y + 30, name, LIME)
    for j, wv in enumerate(wavs):                    # the five sounds, one per lane colour
        yy = y + 76 + j * 18
        d.rectangle([x + 16, yy + 3, x + 26, yy + 13], fill=LANES[j])
        S.draw(im, x + 34, yy, wv, (225, 225, 220))
    # 3 s of it playing: the scope
    t0 = 0.7 + 5.0 * k + 0.5
    seg = pcm[int(t0 * sr):int((t0 + 3.0) * sr)]
    sx0, sx1, mid = x + 16, x + CW - 16, y + 206
    d.line([sx0, mid, sx1, mid], fill=DARK)
    peak = max(1.0, float(np.abs(seg).max()))
    n = sx1 - sx0
    for i in range(n):
        part = seg[i * len(seg) // n:(i + 1) * len(seg) // n]
        d.line([sx0 + i, mid - part.max() / peak * 26, sx0 + i, mid - part.min() / peak * 26],
               fill=LANES[(i * 5) // n])
    # the spectrum: 16 bands, 40 Hz .. 16 kHz, in lime
    spec = np.abs(np.fft.rfft(seg * np.hanning(len(seg)))) ** 2
    f = np.fft.rfftfreq(len(seg), 1 / sr)
    e = np.geomspace(40, 16000, 17)
    bands = np.array([spec[(f >= a) & (f < b)].sum() + 1e-9 for a, b in zip(e[:-1], e[1:])])
    lvl = np.clip((10 * np.log10(bands / bands.max()) + 48) / 48 * 5, 0, 5).round().astype(int)
    bw = (CW - 32) // 16
    for b in range(16):
        for r in range(5):
            d.rectangle([x + 16 + b * bw, y + CH - 16 - r * 8 - 5, x + 16 + b * bw + bw - 4, y + CH - 16 - r * 8],
                        fill=LIME if r < lvl[b] else (30, 34, 20))
out = ROOT / "docs/showcase/kalk-kits.png"
im.save(out, optimize=True)
print("kits ->", out.relative_to(ROOT))
