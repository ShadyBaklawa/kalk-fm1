/* SPDX-License-Identifier: GPL-3.0-only */
/* KALK's sequencer on its own: SQUEEZE (the roll, the silence, the drop, letting go) and the RMX LFO (RMX2). A single kick on step 1: at depth 0 it plays where 0.2 played it;
 * at depth D (any shape, any rate) every kick lands within D steps of step 1; the LANES mask keeps the others still.
 *   cc -O2 -Ifirmware/src -o build/host/seq_test tests/seq_test.c -lm && build/host/seq_test */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "kalk_model.h"
static project_t P;
#include "kalk_dsp.h"
#include "kalk_voice.c"
#include "kalk_seq.c"

static int fails;
static void check(int ok, const char *what)
{
    printf("%-4s %s\n", ok ? "ok" : "FAIL", what);
    if (!ok) fails++;
}

/* play `bars` bars; hits[lane][n] = the step (counted from the start) of each hit; returns the hits per lane */
static uint32_t hits[3][1024], nh[3];
static void play(uint32_t bars)
{
    uint32_t t, last_q = 0;
    memset(nh, 0, sizeof nh);
    hitq_r = hitq_w = 0;
    tempo_inc = (uint32_t)((double)Q24 / 5512.5);   /* 120 BPM */
    play_req = 1;
    for (t = 0; t < bars * 16u * 5513u / 32u + 4u; t++) {
        seq_tick(32);
        while (hitq_r != hitq_w) {
            uint32_t note = hitq[hitq_r % 32u], l = note == 36u ? 0u : note == 38u ? 1u : 2u;
            hitq_r++;
            if (nh[l] < 1024u) hits[l][nh[l]++] = gstep;
        }
        (void)last_q;
    }
    stop_req = 1;
    seq_tick(32);
}

/* SQUEEZE: `ticks` more, the hits by 16th from gstep `from`; h[lane][16th] */
static uint32_t sq_h[3][160];
static void run_to(uint32_t step)               /* on to the start of gstep `step` */
{
    while (gstep < step) {
        seq_tick(32);
        while (hitq_r != hitq_w) {
            uint32_t note = hitq[hitq_r++ % 32u];
            if (gstep < 160u) sq_h[note == 36u ? 0 : note == 38u ? 1 : 2][gstep]++;
        }
    }
}
static uint32_t sum(uint32_t l, uint32_t a, uint32_t b) { uint32_t n = 0; while (a < b) n += sq_h[l][a++]; return n; }
static void sq_start(uint32_t bars, uint32_t press)   /* play, SEL + NOW during step `press` */
{
    memset(sq_h, 0, sizeof sq_h);
    hitq_r = hitq_w = 0;
    P.qz[QZ_BARS] = (uint8_t)bars; P.qz[QZ_ROLL] = P.qz[QZ_RISE] = P.qz[QZ_DROP] = 100;
    stop_req = 1; seq_tick(32);
    play_req = 1; seq_tick(32);
    hitq_r = hitq_w; sq_h[0][0] = P.main[0][0][0] & ST_ON;
    run_to(press);
    qz_req = 1;
}
static void squeeze_tests(void)
{
    static project_t was;
    uint32_t i, b, ok = 1, d0;
    for (i = 0; i < 16u; i += 4u) { P.main[0][0][i] = P.main[1][0][i] = ST_ON; P.main[0][2][i + 2u] = ST_ON; }
    P.main[0][0][1] = 0;
    P.main[1][0][2] = ST_ON;                    /* (B: known by its extra kick on step 3) */
    was = P;
    sq_start(3, 5);                             /* 4 bars, pressed on step 6: bars 2..5, the drop on bar 6 */
    memcpy(was.qz, P.qz, 4);
    d0 = qz_drops;
    run_to(16);
    check(sum(1, 0, 16) == 2u, "SQUEEZE: until the next bar the pattern plays on");
    run_to(79); i = qz_st;
    run_to(96);
    check(sum(1, 16, 32) == 4u && sum(1, 32, 48) == 8u && sum(1, 48, 64) == 16u && sum(1, 64, 76) == 24u,
          "SQUEEZE 4 BAR: the roll is 1/4, 1/8, 1/16, then 1/32");
    check(sum(0, 16, 76) == 15u && i == QZ_GAP && !(sum(0, 76, 80) + sum(1, 76, 80) + sum(2, 76, 80)),
          "SQUEEZE: the kick goes on; the last beat: not a hit");
    check(qz_st == QZ_OFF && (uint8_t)(qz_drops - d0) == 1u && sq_h[0][80] == 1u && sum(0, 80, 96) == 4u && sum(1, 80, 96) == 2u,
          "SQUEEZE: the drop on the one, the pattern as it was");
    check(!memcmp(&was, &P, sizeof P), "SQUEEZE: the project not touched");
    for (b = 1; b <= 4u; b++) {                 /* every length ends where it should */
        d0 = qz_drops; sq_start(b, 5);
        run_to(16u + (16u << (b - 1u)) - 1u); ok &= qz_drops == (uint8_t)d0 && qz_st == QZ_GAP;
        run_to(16u + (16u << (b - 1u)) + 1u); ok &= qz_drops == (uint8_t)(d0 + 1u) && qz_st == QZ_OFF;
    }
    check(ok, "SQUEEZE 1, 2, 4, 8 BAR: silent to the last step, then the drop");
    for (ok = 1, i = 1; i <= 16u; i++) {        /* any LEN: no hang, a drop */
        P.len = (uint8_t)i; d0 = qz_drops; sq_start(2, 1); run_to(1u + 4u * i); ok &= qz_drops == (uint8_t)(d0 + 1u);
    }
    P.len = 16;
    check(ok, "SQUEEZE at every LEN 1..16: it drops");
    sq_start(3, 5); d0 = qz_drops; run_to(40); qz_req = 1; run_to(64);
    check(qz_st == QZ_OFF && qz_drops == (uint8_t)d0 && sum(1, 48, 64) == 2u, "SQUEEZE again: let go at once, the snare's own steps back, no drop");
    sq_start(3, 5); run_to(40); stop_req = 1; seq_tick(32);
    check(qz_st == QZ_OFF, "SQUEEZE: STOP ends it");
    sq_start(2, 5); run_to(20); next_pat = 1; run_to(33); ok = cur_pat == 0u; run_to(49);
    check(ok && cur_pat == 1u, "SQUEEZE: a pattern picked meanwhile comes in on the drop");
    stop_req = 1; seq_tick(32); cur_pat = 0;
    P.mute = 1u << L_SNARE; sq_start(1, 5); run_to(32);
    check(!sum(1, 0, 32), "SQUEEZE: a muted snare doesn't roll");
    P.mute = 0;
    sq_start(1, 5); P.qz[QZ_ROLL] = 0; P.qz[QZ_DROP] = 0; run_to(33);
    check(sum(1, 16, 32) == 2u && sum(0, 16, 32) == 4u, "SQUEEZE ROLL 0, DROP 0: the pattern's own snare, no silence");
    P.qz[QZ_ROLL] = 100;
    stop_req = 1; seq_tick(32); hitq_r = hitq_w; memset(sq_h, 0, sizeof sq_h);
    play_req = 1; qz_req = 1; seq_tick(32);
    check(qz_st == QZ_BUILD, "SQUEEZE from stopped: the first bar is the build");
    stop_req = 1; seq_tick(32);
    {   /* a MIDI clock at 150 BPM, KALK's own tempo 120: it follows, and still drops on the one */
        uint32_t t;
        ext_clk = 0; ext_lock = 1; d0 = qz_drops; sq_start(2, 0);
        for (i = t = 0; gstep < 49u && t < 20000u; t++) {
            ext_clk = (uint32_t)((uint64_t)t * 32u * 6u / 4410u);
            seq_tick(32);
            if (!i && qz_drops != (uint8_t)d0) i = gstep;
        }
        check(i == 48u, "SQUEEZE on a MIDI clock: the drop on the bar");
        ext_lock = 0; stop_req = 1; seq_tick(32);
    }
}

int main(void)
{
    uint32_t i, d, sh, rt;
    memset(&P, 0, sizeof P);
    memcpy(P.vp, VP_DEFAULT, sizeof VP_DEFAULT);
    P.len = 16; P.rlanes = 7; P.r2rate = 2;
    P.main[0][0][1] = ST_ON;                    /* a kick on step 2 (index 1) */
    P.main[0][1][4] = P.main[0][1][12] = ST_ON; /* snares on 5 and 13 */
    remix_build();

    play(4);
    {
        int same = nh[0] == 4u;
        for (i = 0; i < nh[0]; i++) same &= hits[0][i] == 1u + 16u * i;
        check(same, "RMX LFO depth 0: the kick plays where it did (step 2 of each bar)");
    }
    {
        int bad = 0, moved = 0;
        for (d = 1; d <= 15u; d += 7u)
            for (sh = 0; sh < NR2; sh++)
                for (rt = 0; rt < 6u; rt += 2u) {
                    P.r2depth = (uint8_t)d; P.r2shape = (uint8_t)sh; P.r2rate = (uint8_t)rt;
                    play(8);
                    for (i = 0; i < nh[0]; i++) {
                        int32_t p = (int32_t)(hits[0][i] % 16u) - 1, dist = abs(p) < 8 ? abs(p) : 16 - abs(p);
                        if (dist > (int32_t)d) { bad++; printf("     depth %u shape %u rate %u: a kick at step %u\n", d, sh, rt, hits[0][i] % 16u + 1u); }
                        if (dist) moved = 1;
                    }
                }
        check(!bad, "RMX LFO: every kick within DEPTH steps of where it was (every shape, depth, rate)");
        check(moved, "RMX LFO: it does move them");
    }
    {   /* LANES without the snare: the snare stays on 5 and 13 */
        int still = 1;
        P.r2depth = 6; P.r2shape = R2_RANDOM; P.rlanes = 1;   /* the kick only */
        play(8);
        for (i = 0; i < nh[1]; i++) still &= (hits[1][i] % 16u == 4u || hits[1][i] % 16u == 12u);
        check(still && nh[1] == 16u, "RMX LFO: LANES leaves the other lanes where they are");
    }
    P.r2depth = 0; P.rlanes = 7;
    squeeze_tests();
    printf(fails ? "SEQ TESTS FAILED (%d)\n" : "SEQ TESTS PASSED\n", fails);
    return fails != 0;
}
