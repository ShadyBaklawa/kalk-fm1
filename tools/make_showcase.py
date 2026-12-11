#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
"""KALK's README pictures from the firmware source run on this computer (tests/run_host.sh):
  docs/showcase/kalk-screens.png   twelve real screens in a grid, captioned in the screen's own font
  docs/showcase/kalk-live.gif      the screen as it plays (host film mode, tests/scripts/showcase.txt)

  python3 tools/make_showcase.py
"""
import shutil
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from kalk_art import Font, GREY, DARK, OFF  # noqa: E402

# (script, shot ms, caption)
PICK = [
    ("demo", 1000, "KICK SOUND"), ("demo", 18600, "TIE SOUND"), ("kits", 15500, "KIT RUMBLE"),
    ("demo", 18100, "SEQ MAIN"), ("ui", 5000, "CHAIN"), ("demo", 18300, "REMIX"),
    ("pages", 2750, "GATE LANE"), ("demo", 13300, "XFX"), ("ui", 6100, "REC MOTION"),
    ("torsion", 11900, "TORSION"), ("pages", 5550, "TOR ANIM"), ("pulp", 11900, "PULP"),
]
TMP = ROOT / "build/showcase"
TMP.mkdir(parents=True, exist_ok=True)
for script in sorted({p[0] for p in PICK}):
    for old in (ROOT / "build/host").glob("kalk-*.png"):
        old.unlink()
    subprocess.run(["sh", "tests/run_host.sh", f"tests/scripts/{script}.txt"], cwd=ROOT, check=True,
                   stdout=subprocess.DEVNULL)
    for png in (ROOT / "build/host").glob("kalk-*.png"):
        shutil.move(png, TMP / f"{script}-{png.name}")

S, G, CAP, COLS = 360, 24, 36, 4
rows = (len(PICK) + COLS - 1) // COLS
im = Image.new("RGB", (COLS * S + (COLS + 1) * G, rows * (S + CAP) + (rows + 1) * G), OFF)
d = ImageDraw.Draw(im)
font = Font("S")
for i, (script, ms, cap) in enumerate(PICK):
    x, y = G + (i % COLS) * (S + G), G + (i // COLS) * (S + CAP + G)
    d.rectangle([x - 4, y - 4, x + S + 3, y + S + CAP + 3], fill=(18, 18, 18), outline=DARK, width=2)
    im.paste(Image.open(TMP / f"{script}-kalk-{ms}.png").resize((S, S), Image.NEAREST), (x, y))
    font.draw(im, x + (S - font.width(cap)) // 2, y + S + 10, cap, GREY)
out = ROOT / "docs/showcase/kalk-screens.png"
out.parent.mkdir(parents=True, exist_ok=True)
im.save(out, optimize=True)
print("showcase ->", out.relative_to(ROOT))

# the GIF: 12 frames a second of the first 14 s of the showcase script
FPS, SECS, SIZE = 12, 14, 320
film = ROOT / "build/film"
film.mkdir(parents=True, exist_ok=True)
for old in film.glob("f-*.ppm"):
    old.unlink()
exe = ROOT / "build/host/kalk"
subprocess.run(["cc", "-O2", "-Wall", "-Wno-unused-function", "-DDINGHY_HOST", '-DAPP_VER="dev"', "-Ifirmware/hal",
                "-Ifirmware/src", "-Ifirmware/gen", "-o", str(exe), "firmware/src/kalk.c"], cwd=ROOT, check=True)
subprocess.run([str(exe), str(film / "f"), "tests/scripts/showcase.txt", str(FPS)], cwd=ROOT, check=True,
               stdout=subprocess.DEVNULL)
frames = []
for p in sorted(film.glob("f-*.ppm")):
    f = Image.open(p).convert("RGB")
    if not frames and f.getbbox() is None:
        continue
    frames.append(f.resize((SIZE, SIZE), Image.NEAREST).quantize(colors=96, method=Image.Quantize.MEDIANCUT))
    if len(frames) >= FPS * SECS:
        break
gif = ROOT / "docs/showcase/kalk-live.gif"
frames[0].save(gif, save_all=True, append_images=frames[1:], duration=round(1000 / FPS), loop=0, optimize=True)
print("gif ->", gif.relative_to(ROOT), len(frames), "frames,", gif.stat().st_size // 1024, "KB")
