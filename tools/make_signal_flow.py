#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
"""KALK's signal flow in the screen's font and colours: docs/signal-flow.png. It follows the code: kalk_voice.c for
the five voices, fx_render() in kalk_fx.c for the order of the effects (the same in 0.8.1 and on main).

  python3 tools/make_signal_flow.py
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from kalk_art import Font, LANES, LIME, GREY, DARK, PURPLE, OFF  # noqa: E402

W, H = 1900, 900
im = Image.new("RGB", (W, H), OFF)
d = ImageDraw.Draw(im)
S, L = Font("S"), Font("L")
WHITE, LINE, RED = (225, 225, 220), (120, 120, 115), (255, 60, 60)
d.rectangle([12, 12, W - 13, H - 13], fill=(16, 16, 16), outline=DARK, width=3)


def box(x, y, w, h, label, sub=None, col=WHITE, edge=DARK):
    d.rectangle([x, y, x + w, y + h], fill=(28, 28, 28), outline=edge, width=3)
    ty = y + (h - (16 if not sub else 34)) // 2
    S.draw(im, x + (w - S.width(label)) // 2, ty, label, col)
    if sub:
        S.draw(im, x + (w - S.width(sub)) // 2, ty + 18, sub, GREY)


def arrow(x0, y0, x1, y1, col=LINE, wdt=3):
    d.line([x0, y0, x1, y1], fill=col, width=wdt)
    if x1 != x0:
        s = 1 if x1 > x0 else -1
        d.polygon([(x1, y1), (x1 - 12 * s, y1 - 7), (x1 - 12 * s, y1 + 7)], fill=col)
    else:
        s = 1 if y1 > y0 else -1
        d.polygon([(x1, y1), (x1 - 7, y1 - 12 * s), (x1 + 7, y1 - 12 * s)], fill=col)


L.draw(im, 40, 30, "SIGNAL FLOW", LIME)
S.draw(im, 40 + L.width("SIGNAL FLOW") + 30, 42, "STEREO 44.1 KHZ  /  FOLLOWS KALK_VOICE.C AND FX_RENDER() IN KALK_FX.C", GREY)

# the sequencer and the MOD lane
box(40, 90, 300, 64, "SEQUENCER", "MAIN A-D, LANES, REMIX, LFO", col=LIME, edge=LIME)
box(400, 90, 330, 64, "MOD LANE", "VAL 1-15 PER STEP", col=LANES[5], edge=LANES[5])
S.draw(im, 760, 112, "MOD> WAV / PITCH / DECAY / CUT, FILTER > MOD, XFX MOD>FX", LANES[5])

# five strips
names = [("KICK", "SAT CLICK SWEEP"), ("SNARE", "SAT SNAPPY FLAM"), ("HAT", "OPEN, 808 MODE"),
         ("TIE", "FM TONE, GLIDE"), ("POD", "STRUCK, ZAP")]
stages = [("WAV", "SYNTH OR SAMPLE"), ("ENV", "TUNE DECAY HOLD"), ("FILTER", "LP / BP / HP"),
          ("GAIN", "ACC, PAN"), ("SEND (0.9)", "CRUSH TOR DLY REV")]
y0, rh, gap = 190, 84, 20
SX, SW, CW, CG = 40, 200, 152, 14
mix_x = SX + SW + len(stages) * (CW + CG) + 28
for r, (nm, sub) in enumerate(names):
    y = y0 + r * (rh + gap)
    box(SX, y, SW, rh, nm, sub, col=LANES[r], edge=LANES[r])
    x = SX + SW
    for i, (st, ss) in enumerate(stages):
        arrow(x, y + rh // 2, x + CG, y + rh // 2)
        edge = PURPLE if st.startswith("SEND") else DARK
        box(x + CG, y + 8, CW, rh - 16, st, ss, edge=edge)
        x += CG + CW
    arrow(x, y + rh // 2, mix_x, y + rh // 2)
arrow(190, 154, 190, y0)
d.line([565, 154, 565, 172], fill=LANES[5], width=2)
for xx in range(565, mix_x - 50, 16):
    d.line([xx, 172, xx + 8, 172], fill=LANES[5], width=2)
mix_bot = y0 + 5 * (rh + gap) - gap
d.rectangle([mix_x, y0, mix_x + 14, mix_bot], fill=WHITE)
S.draw(im, mix_x - 24, y0 - 24, "MIX", WHITE)

# the effects, in fx_render()'s order, as two columns
chain = [("PULP", "PERC AT YOUR DRUMS' PITCH"), ("GATE PRE", "THE GATE LANE, PRE FX"),
         ("TORSION", "ANIMATED CRUSHER"), ("XFX", "18 TYPES, RECORDED X/Y"),
         ("FILTER", "+ FOLLOW, MOD LANE"), ("EQ", "LO MID HI AMP"),
         ("DELAY", "TAPE RESON DELAY"), ("REVERB", "4-LINE FDN"),
         ("OUT", "GAIN PITCH DIRT NORM"), ("GATE POST", "THE GATE LANE, POST FX")]
cx0, cw, ch, cg = mix_x + 80, 280, 66, 26
arrow(mix_x + 14, y0 + 33, cx0, y0 + 33, col=WHITE)
for i, (nm, sub) in enumerate(chain):
    col_i, row = divmod(i, 5)
    x = cx0 + col_i * (cw + 70)
    y = y0 + row * (ch + cg)
    edge = LIME if nm in ("TORSION", "XFX", "PULP") else RED if nm.startswith("GATE") else DARK
    box(x, y, cw, ch, nm, sub, col=LIME if edge == LIME else WHITE, edge=edge)
    if row:
        arrow(x + cw // 2, y - cg, x + cw // 2, y)
# column 1's end to column 2's top
x1 = cx0 + cw // 2
yb = y0 + 4 * (ch + cg) + ch
x2 = cx0 + cw + 70 + cw // 2
d.line([x1, yb, x1, yb + 24], fill=LINE, width=3)
d.line([x1, yb + 24, cx0 + cw + 35, yb + 24], fill=LINE, width=3)
d.line([cx0 + cw + 35, yb + 24, cx0 + cw + 35, y0 - 30], fill=LINE, width=3)
d.line([cx0 + cw + 35, y0 - 30, x2, y0 - 30], fill=LINE, width=3)
arrow(x2, y0 - 30, x2, y0)

# outputs
oy = y0 + 4 * (ch + cg) + ch + 70
ox = cx0 + cw + 70
arrow(x2, y0 + 4 * (ch + cg) + ch, x2, oy)
box(ox - 40, oy, 180, 60, "HEADPHONES", "LINE OUT")
box(ox + 160, oy, 180, 60, "USB AUDIO", "TO THE COMPUTER")

# SEND note and legend
S.draw(im, SX, mix_bot + 30, "SEND (PURPLE): ON MAIN FOR 0.9, NOT IN 0.8.1. THERE, EVERY VOICE SENDS ALL OF ITSELF TO TORSION,", PURPLE)
S.draw(im, SX, mix_bot + 50, "THE DELAY AND THE REVERB.", PURPLE)
ly = H - 60
for i, (col, lab) in enumerate([(LANES[0], "THE FIVE VOICES"), (LIME, "KALK'S OWN EFFECTS"), (RED, "GATE LANE"),
                                 (LANES[5], "MOD LANE"), (PURPLE, "COMING IN 0.9")]):
    x = 40 + i * 360
    d.rectangle([x, ly, x + 22, ly + 22], fill=col)
    S.draw(im, x + 34, ly + 3, lab, GREY)
out = ROOT / "docs/signal-flow.png"
im.save(out, optimize=True)
print("signal flow ->", out.relative_to(ROOT))
