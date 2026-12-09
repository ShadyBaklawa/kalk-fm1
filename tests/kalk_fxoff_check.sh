#!/bin/sh
# SPDX-License-Identifier: GPL-3.0-only
# SEL + FX on the host (Python's standard library + Pillow, as in CI): tests/scripts/fxoff.txt turns every effect
# up, then SEL + FX: the bars after it should sound like tests/scripts/fxoff_ref.txt (never wet), the pattern kept;
# SEL + FX again: wet as before.
set -e
cd "$(dirname "$0")/.."
sh tests/run_host.sh tests/scripts/fxoff_ref.txt >/dev/null
mv build/host/kalk.wav build/host/fxoff_ref.wav
for t in 3800 8100 15800; do mv build/host/kalk-$t.png build/host/fxoff_ref-$t.png; done
sh tests/run_host.sh tests/scripts/fxoff.txt >/dev/null
python3 - <<'PY'
import wave, array, math, sys
from PIL import Image
def load(f):
    w = wave.open(f); r = w.getframerate()
    a = array.array("h", w.readframes(w.getnframes()))
    return [(a[i] + a[i + 1]) / 65536 for i in range(0, len(a), 2)], r
def part(x, r, t0, t1): return x[int(t0 / 1000 * r): int(t1 / 1000 * r)]
def feat(s, r):
    """per 16th (124 BPM): the level (dB) of the low end, the whole and the top end"""
    n = int(r * 60 / 124 / 4); f = []; lp = prev = 0.0; k = 1 - math.exp(-2 * math.pi * 150 / r)
    for i in range(0, len(s) - n, n):
        el = ea = eh = 1e-9
        for v in s[i:i + n]:
            lp += k * (v - lp); el += lp * lp; ea += v * v; eh += (v - prev) ** 2; prev = v
        f += [10 * math.log10(e / n) for e in (el, ea, eh)]
    return f
def dist(a, b): return math.sqrt(sum((p - q) ** 2 for p, q in zip(a, b)) / len(a))
ok = True
def check(name, cond):
    global ok
    print(("ok   " if cond else "FAIL ") + name); ok &= bool(cond)
x, r = load("build/host/kalk.wav"); d, _ = load("build/host/fxoff_ref.wav")
bar = 60000 / 124 * 4
wet = lambda t: feat(part(x, r, t, t + bar), r)
dry = lambda t: feat(part(d, r, t, t + bar), r)
t_on, t_off, t_back = 100 + 2 * bar, 100 + 6 * bar, 100 + 9 * bar   # (bar-aligned: a bar each, tails let go)
before = dist(wet(t_on), dry(t_on)); after = dist(wet(t_off), dry(t_off)); back = dist(wet(t_back), dry(t_back))
check("effects up: far from dry (%.1f dB > 3)" % before, before > 3)
check("SEL + FX: two bars on, the same as never wet (%.2f dB < 0.5)" % after, after < 0.5)
check("SEL + FX again: wet as before (%.1f dB from dry > 3, %.1f from before)" % (back, dist(wet(t_back), wet(t_on))),
      back > 3 and dist(wet(t_back), wet(t_on)) < 3)   # (the tails built up again differ a little)
def top(f): return Image.open(f).convert("RGB").crop((0, 0, 480, 32)).tobytes()
def ring(f): return Image.open(f).convert("RGB").crop((60, 40, 420, 380))
check("the top line changes at each SEL + FX (FX OFF, then FX BACK)",
      len({top("build/host/kalk-%d.png" % t) for t in (3800, 8100, 15800)}) == 3)
check("the pattern kept: the ring after SEL + FX is the dry run's",
      ring("build/host/kalk-8100.png").tobytes() == ring("build/host/fxoff_ref-8100.png").tobytes())
sys.exit(0 if ok else 1)
PY
