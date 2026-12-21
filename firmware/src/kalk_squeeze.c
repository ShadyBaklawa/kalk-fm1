/* SPDX-License-Identifier: GPL-3.0-only */
/* KALK: SQUEEZE, what it does to the mix (kalk_seq.c: when, and the snare roll). In fx_render, around OUT:
 *
 *   BUILD    RISE: a resonant high pass climbs (25 Hz to ~1.6 kHz) and band-passed noise swells with it
 *   GAP      silence, faded in 5 ms
 *   the drop everything back within a millisecond; DROP: a sub boom (~140 falling to 40 Hz) and a noise crash
 *
 * At rest it returns at once: the sound is what it was, bit for bit. */
static struct {
    svf_t hp[2], bp[2];
    int32_t mix, open;                          /* the high pass and the noise in; the gap's gate (32767: open) */
    int32_t idx8, nlev;                         /* the sweep's place in SVF_G (Q8), the noise's level: kept while mix fades */
    uint32_t rng, ph, boom, fall, crash;        /* its own noise: the hats' stays as it was */
    int32_t lp[2];
    uint8_t drops, on;
} Z = {.open = 32767, .rng = 0x9E3779B9u};

static int32_t qz_noise(void) { Z.rng ^= Z.rng << 13; Z.rng ^= Z.rng >> 17; Z.rng ^= Z.rng << 5; return (int32_t)Z.rng >> 17; }
static void qz_svf(svf_t *f, int32_t i8, uint32_t res)   /* between two of SVF_G's entries: a sweep without steps */
{
    uint32_t i = (uint32_t)clampi(i8, 0, 126 * 256) >> 8, fr = (uint32_t)i8 & 255u;
    svf_set(f, SVF_G[i] + (((SVF_G[i + 1u] - SVF_G[i]) * fr) >> 8), res);
}

static void squeeze(int32_t *b, uint32_t n)
{
    int32_t rise = P.qz[QZ_RISE], tmix, topen;
    uint32_t i, c;
    if (Z.drops != qz_drops) {                  /* the bar's first step: the impact */
        Z.drops = qz_drops;
        if (P.qz[QZ_DROP]) { Z.boom = Z.fall = Z.crash = ENV_ONE; Z.ph = 0; Z.lp[0] = Z.lp[1] = 0; }
    }
    if (qz_st < QZ_BUILD && !Z.mix && Z.open == 32767) { Z.on = 0; return; }
    if (!Z.on) for (c = 0; c < 2u; c++) { svf_reset(&Z.hp[c]); svf_reset(&Z.bp[c]); }
    Z.on = 1;
    if (qz_st == QZ_BUILD) {
        int32_t pr = qz_progress();
        Z.idx8 = MUL15(pr, 80 * 256) * rise / 127;
        Z.nlev = MUL15(MUL15(pr, pr), rise * 150);
    }
    if (Z.mix || (qz_st == QZ_BUILD && rise))
        for (c = 0; c < 2u; c++) {
            qz_svf(&Z.hp[c], Z.idx8, 84);
            qz_svf(&Z.bp[c], 62 * 256 + Z.idx8 * 3 / 4 + (int32_t)c * 384, 70);   /* (a little apart: wide) */
        }
    tmix = qz_st == QZ_BUILD && rise ? 32767 : qz_st == QZ_GAP ? Z.mix : 0;
    topen = qz_st == QZ_GAP ? 0 : 32767;
    for (i = 0; i < n; i++) {
        Z.mix += clampi(tmix - Z.mix, -1024, 1024);
        Z.open += clampi(topen - Z.open, -150, 1024);
        for (c = 0; c < 2u; c++) {
            int32_t x = b[2u * i + c];
            if (Z.mix) {
                int32_t w = svf_run(&Z.hp[c], x, 2) + MUL15(svf_run(&Z.bp[c], qz_noise(), 1), Z.nlev);
                x = mix15(x, w, Z.mix);
            }
            b[2u * i + c] = Z.open == 32767 ? x : MUL15(x, Z.open);
        }
    }
}

/* the impact, after OUT: NORM would only turn the beat down to fit it; here it takes the room NORM leaves on top */
static void squeeze_hit(int32_t *b, uint32_t n)
{
    int32_t vol = clampi((int32_t)P.fx[FX_GAIN] * P.fx[FX_GAIN] * 8, 0, 32767);   /* (GAIN, up to 1x) */
    int32_t bl = MUL15((int32_t)P.qz[QZ_DROP] * 130, vol), cl = MUL15((int32_t)P.qz[QZ_DROP] * 200, vol), nz;
    uint32_t i, c;
    if (!Z.boom && !Z.crash) return;
    for (i = 0; i < n; i++) {
        if (Z.boom) {
            int32_t s = MUL15(sin15(Z.ph), MUL15((int32_t)(Z.boom >> 15), bl));
            Z.ph += 3895660u + (uint32_t)(((uint64_t)Z.fall * 38956600u) >> 32);   /* 40 Hz, +100 Hz at first */
            Z.boom -= Z.boom >> 14; Z.fall -= Z.fall >> 11;
            if (Z.boom < 1u << 17) Z.boom = 0;
            b[2u * i] += s; b[2u * i + 1u] += s;
        }
        if (Z.crash) {
            for (c = 0; c < 2u; c++) {          /* white noise less its lows */
                nz = qz_noise();
                Z.lp[c] += (nz - Z.lp[c]) >> 2;
                b[2u * i + c] += MUL15(nz - Z.lp[c], MUL15((int32_t)(Z.crash >> 15), cl));
            }
            Z.crash -= Z.crash >> 14;
            if (Z.crash < 1u << 17) Z.crash = 0;
        }
        b[2u * i] = limit15(b[2u * i]);
        b[2u * i + 1u] = limit15(b[2u * i + 1u]);
    }
}
