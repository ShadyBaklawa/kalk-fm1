#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
"""KALK's README banner: the wordmark in the firmware's own font and lime, the lime-slice screen as it plays, and
the demo's real sound as six lane-coloured traces. docs/brand/kalk-banner.png.

  sh tests/run_host.sh tests/scripts/demo.txt      # build/host/kalk.wav and kalk-*.png, from the firmware source
  python3 tools/make_banner.py
"""
import struct
import sys
import wave
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from kalk_art import Font, LANES, LIME, GREY, DARK, PEEL, PITH, OFF  # noqa: E402


def main():
    W, H = 1800, 560
    im = Image.new("RGB", (W, H), OFF)
    d = ImageDraw.Draw(im)
    L, S = Font("L"), Font("S")

    # the slice: the screen at 3000 ms of the demo, in a peel-green ring
    shot = ROOT / "build/host/kalk-3000.png"
    cx, cy, R = 1480, H // 2, 236
    for r, col in ((R + 18, PEEL), (R + 8, PITH)):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
    if shot.exists():
        sc = Image.open(shot).convert("RGB").crop((65, 20, 415, 370)).resize((2 * R, 2 * R), Image.NEAREST)
        mask = Image.new("L", sc.size, 0)
        ImageDraw.Draw(mask).ellipse([12, 12, 2 * R - 13, 2 * R - 13], fill=255)
        im.paste(sc, (cx - R, cy - R), mask)

    # the wordmark: FONT_L at 7x
    sc = 7
    L.draw(im, 70, 40, "KALK", LIME, scale=sc)
    y = 40 + 32 * sc + 6
    S.draw(im, 78, y, "A BEAT COMPOSER FOR THE M-VAVE FM-1", (225, 225, 220), scale=2)

    # six traces, one per lane colour, of the demo's sound in turn
    try:
        w = wave.open(str(ROOT / "build/host/kalk.wav"))
        sr, ch = w.getframerate(), w.getnchannels()
        w.setpos(int(2.0 * sr))
        raw = w.readframes(int(6 * sr))
        s = struct.unpack("<%dh" % (len(raw) // 2), raw)
        mono = [(s[i] + s[i + 1]) / 2 if ch == 2 else s[i] for i in range(0, len(s), ch)]
        x0, x1, ty0 = 78, 1170, y + 56
        rh = 22
        for lane in range(6):
            seg = mono[lane * len(mono) // 6:(lane + 1) * len(mono) // 6]
            peak = max(1, max(abs(v) for v in seg))
            mid = ty0 + lane * (rh + 6) + rh // 2
            d.line([x0, mid, x1, mid], fill=DARK)
            n = x1 - x0
            for i in range(n):
                part = seg[i * len(seg) // n:(i + 1) * len(seg) // n] or [0]
                hi, lo = max(part) / peak, min(part) / peak
                d.line([x0 + i, mid - hi * rh / 2, x0 + i, mid - lo * rh / 2], fill=LANES[lane])
    except (FileNotFoundError, wave.Error):
        S.draw(im, 78, y + 80, "RUN tests/run_host.sh tests/scripts/demo.txt FIRST", (255, 60, 60))

    S.draw(im, 78, H - 50, "FM-1_846   GPL-3.0   CC0 SOUNDS   KICK SNARE HAT TIE POD", GREY)
    out = ROOT / "docs/brand/kalk-banner.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    im.save(out, optimize=True)
    print("banner ->", out.relative_to(ROOT))


if __name__ == "__main__":
    main()
