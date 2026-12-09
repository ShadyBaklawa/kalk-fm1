#!/bin/sh
# SPDX-License-Identifier: GPL-3.0-only
# The SEND page on the host (Python's standard library + Pillow, as in CI): tests/scripts/sends.txt against
# tests/scripts/sends_ref.txt (the same, every voice sending all). The kick kept out of TORSION, DLY and REV: less
# low end between its hits (no echoes, no tail); CRUSH on the hat: its bars sound otherwise; nothing clips.
set -e
cd "$(dirname "$0")/.."
sh tests/run_host.sh tests/scripts/sends_ref.txt >/dev/null
mv build/host/kalk.wav build/host/sends_ref.wav
sh tests/run_host.sh tests/scripts/sends.txt >/dev/null
cp build/host/kalk.wav build/host/sends.wav
for t in 4300 8100 12000 15900; do cp build/host/kalk-$t.png build/host/sends-$t.png; done
# the kick soloed from bar 3 (LFO): its sends at 0, against every effect off there (SEL + FX), sends full
sed 's/^3960 btn 8$/3960 btn 8\n3962 btn 5/' tests/scripts/sends.txt > build/host/sends_solo.txt
sed 's/^3960 btn 8$/3960 btn 8\n3962 btn 5\n3963 btndown 3\n3964 btn 2\n3965 btnup 3/; /^3965 enc 0 -1$/d' tests/scripts/sends_ref.txt > build/host/sends_off.txt
for f in sends_solo sends_off; do sh tests/run_host.sh build/host/$f.txt >/dev/null; cp build/host/kalk.wav build/host/$f.wav; done
python3 - <<'PY'
import wave, array, math, sys
from PIL import Image
def load(f):
    w = wave.open(f); r = w.getframerate()
    a = array.array("h", w.readframes(w.getnframes()))
    return [(a[i] + a[i + 1]) / 65536 for i in range(0, len(a), 2)], r
x, r = load("build/host/sends.wav"); y, _ = load("build/host/sends_ref.wav")
xs, _ = load("build/host/sends_solo.wav"); ys, _ = load("build/host/sends_off.wav")
s16 = 60000 / 124 / 4; t0 = 100
def low_db(s, a, b):                            # the level under ~120 Hz from a to b ms
    k = 1 - math.exp(-2 * math.pi * 120 / r); lp = 0.0; e = 1e-12; i0, i1 = int(a / 1000 * r), int(b / 1000 * r)
    for v in s[i0 - 2000:i1]:
        lp += k * (v - lp)
    lp = 0.0
    for i, v in enumerate(s[i0 - 2000:i1]):
        lp += k * (v - lp)
        if i >= 2000: e += lp * lp
    return 10 * math.log10(e / (i1 - i0))
def gaps(s):                                    # bars 3-4: the 16ths between the kicks (steps 2, 6, 10, 14)
    return sum(low_db(s, t0 + (bar * 16 + st) * s16, t0 + (bar * 16 + st + 1) * s16) for bar in (2, 3) for st in (2, 6, 10, 14)) / 8
def feat(s, a, b):
    n = int(r * s16 / 1000); out = []; prev = 0.0
    for i in range(int(a / 1000 * r), int(b / 1000 * r) - n, n):
        eh = 1e-12
        for v in s[i:i + n]: eh += (v - prev) ** 2; prev = v
        out.append(10 * math.log10(eh / n))
    return out
ok = True
def check(name, cond):
    global ok
    print(("ok   " if cond else "FAIL ") + name); ok &= bool(cond)
i0, i1 = int((t0 + 2 * 16 * s16 + 150) / 1000 * r), int((t0 + 4 * 16 * s16) / 1000 * r)
ek = sum(v * v for v in ys[i0:i1]); ed = sum((p - q) ** 2 for p, q in zip(xs[i0:i1], ys[i0:i1]))
dk = 10 * math.log10(ed / ek)
check("the kick (soloed) with TOR, DLY, REV at 0: as with every effect off (the difference %.1f dB under it)" % dk, dk < -25)
same = [abs(a - b) for a, b in zip(feat(x, t0 + 50, t0 + 2 * 16 * s16 - 50), feat(y, t0 + 50, t0 + 2 * 16 * s16 - 50))]
check("the two bars before: the same (%.3f dB apart at most)" % max(same), max(same) < 0.01)
hx, hy = feat(x, t0 + 6 * 16 * s16, t0 + 8 * 16 * s16), feat(y, t0 + 6 * 16 * s16, t0 + 8 * 16 * s16)
d = math.sqrt(sum((a - b) ** 2 for a, b in zip(hx, hy)) / len(hx))
check("the hat CRUSHed, out of DLY and REV: its bars' top end otherwise (%.1f dB apart)" % d, d > 1.0)
pk = max(abs(v) for v in x)
check("nothing clips (peak %.2f)" % pk, pk < 0.99)
def top(ms): return Image.open("build/host/sends-%d.png" % ms).convert("RGB").crop((0, 0, 480, 32)).tobytes()
check("each lane's SEND page names itself on the top line", len({top(t) for t in (4300, 8100, 12000, 15900)}) == 4)
sys.exit(0 if ok else 1)
PY
