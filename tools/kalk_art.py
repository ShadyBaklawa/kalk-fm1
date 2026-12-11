#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
"""Shared by KALK's README pictures (make_banner.py, make_showcase.py, ...): the firmware's own fonts, read from
firmware/gen/felucca_font.h (Terminus, 4-bit alpha), and its screen colours (firmware/src/kalk.c)."""
import re
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent

# kalk.c: LANE_COL (KICK SNARE HAT TIE POD MOD), C_LIME, C_GREY, C_DARK and the peel
LANES = [(255, 120, 60), (250, 210, 70), (120, 230, 120), (90, 200, 255), (220, 120, 255), (200, 200, 200)]
LIME, GREY, DARK = (190, 240, 60), (110, 110, 110), (34, 34, 34)
PEEL, PITH, PURPLE, OFF = (40, 105, 30), (20, 28, 8), (120, 40, 150), (10, 10, 10)


def _arr(src, name, typ):
    m = re.search(r"static const %s %s\[\d+\] = \{([^}]*)\}" % (typ, name), src)
    return [int(x, 0) for x in m.group(1).replace("\n", " ").split(",") if x.strip()]


class Font:
    def __init__(self, which):            # "S" (16 px) or "L" (32 px)
        src = (ROOT / "firmware/gen/felucca_font.h").read_text()
        m = re.search(r"static const felucca_font_t FONT_%s = \{ *(\d+), *(\d+), *(\d+), *(\d+)," % which, src)
        self.h, self.pad, self.first, self.last = (int(g) for g in m.groups())
        self.adv = _arr(src, f"FONT_{which}_ADV", "uint8_t")
        self.bw = _arr(src, f"FONT_{which}_BW", "uint8_t")
        self.off = _arr(src, f"FONT_{which}_OFF", "uint16_t")
        self.data = _arr(src, f"FONT_{which}_DATA", "uint8_t")

    def _gi(self, ch):
        c = ord(ch)
        if "a" <= ch <= "z" and self.last < ord("a"):
            c -= 32
        if c < self.first or c > self.last:
            c = ord("?")
        return c - self.first

    def width(self, s, scale=1):
        return sum(self.adv[self._gi(ch)] for ch in s) * scale

    def draw(self, im, x, y, s, col, scale=1):
        """Alpha-blend s onto im at (x, y), each font pixel scale x scale (nearest: the screen's pixels)."""
        px = im.load()
        for ch in s:
            gi = self._gi(ch)
            w, bpr, base = self.bw[gi], (self.bw[gi] + 1) // 2, self.off[gi]
            for gy in range(self.h):
                for gx in range(w):
                    v = self.data[base + gy * bpr + gx // 2]
                    v = (v & 15) if gx & 1 else (v >> 4)
                    if not v:
                        continue
                    for dy in range(scale):
                        for dx in range(scale):
                            X, Y = x + (gx - self.pad) * scale + dx, y + gy * scale + dy
                            if 0 <= X < im.width and 0 <= Y < im.height:
                                r, g, b = px[X, Y][:3]
                                px[X, Y] = tuple(int(o + (c - o) * v / 15) for o, c in zip((r, g, b), col))
            x += self.adv[gi] * scale
        return x


def screen(path, size):
    return Image.open(path).convert("RGB").resize((size, size), Image.NEAREST)
