#!/bin/sh
# SPDX-License-Identifier: GPL-3.0-only
# SQUEEZE on the host (Python's standard library + Pillow, as in CI): tests/scripts/squeeze.txt against
# squeeze_ref.txt, the same bars without it.
set -e
cd "$(dirname "$0")/.."
rm -f build/host/kalk-*.png
sh tests/run_host.sh tests/scripts/squeeze_ref.txt >/dev/null
mv build/host/kalk.wav build/host/squeeze_ref.wav
sh tests/run_host.sh tests/scripts/squeeze.txt >/dev/null
python3 - <<'PY'
import wave, array, math, sys
from PIL import Image
def load(f):
    w = wave.open(f); a = array.array("h", w.readframes(w.getnframes()))
    return [(a[i] + a[i + 1]) / 65536 for i in range(0, len(a), 2)]
x, d = load("build/host/kalk.wav"), load("build/host/squeeze_ref.wav")
R = 44100; BAR = 60 / 124 * 4; T0 = 0.1        # (PLAY at 100 ms)
def part(s, a, b): return s[int((T0 + a * BAR) * R): int((T0 + b * BAR) * R)]   # (bars)
def db(e): return 10 * math.log10(e + 1e-12)
def rms(s): return db(sum(v * v for v in s) / len(s))
def low(s):                                     # under ~100 Hz (two poles)
    k = 1 - math.exp(-2 * math.pi * 100 / R); a = b = e = 0.0
    for v in s: a += k * (v - a); b += k * (a - b); e += b * b
    return db(e / len(s))
ok = True
def check(name, cond):
    global ok
    print(("ok   " if cond else "FAIL ") + name); ok &= bool(cond)
check("the bars before it: the same, bit for bit", part(x, 0, 1.99) == part(d, 0, 1.99))
l0, l1 = low(part(x, 1, 2)), low(part(x, 5, 5.7))
check("RISE: the low end thins out (%.0f dB -> %.0f)" % (l0, l1), l1 < l0 - 20)
check("not quieter for it: the build ends as loud as the bar before (%.1f, %.1f dB)" % (rms(part(x, 5, 5.7)), rms(part(x, 1, 2))),
      rms(part(x, 5, 5.7)) > rms(part(x, 1, 2)) - 3)
check("the silence: the last beat (%.0f dB)" % rms(part(x, 5.78, 5.98)), rms(part(x, 5.78, 5.98)) < -80)
drop, plain = part(x, 6, 6.25), part(d, 6, 6.25)
check("the drop: more low end than the bar alone (%.1f dB, %.1f)" % (low(drop), low(plain)), low(drop) > low(plain) + 2)
check("... and never over full scale", max(map(abs, x)) < 1.0)
a, b = part(x, 9.6, 9.9), part(d, 9.6, 9.9)
check("let go half way: the low end is back (%.1f dB, without it %.1f)" % (low(a), low(b)), abs(low(a) - low(b)) < 3)
def shot(ms): return Image.open("build/host/kalk-%d.png" % ms).convert("RGB")
def height(im):                                 # the slice, down the middle: rows that aren't black (between the texts)
    return sum(1 for y in range(40, 380) if max(im.getpixel((200, y))) > 12)
h = [height(shot(t)) for t in (3800, 8000, 11000, 11500, 11900)]
check("the slice: squashed as it goes, a sliver in the silence, whole on the drop %s" % h, h[0] > h[1] > h[2] > 2 * h[3] and h[4] > h[2])
sys.exit(0 if ok else 1)
PY
