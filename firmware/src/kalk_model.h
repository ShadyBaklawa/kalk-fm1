/* SPDX-License-Identifier: GPL-3.0-only */
/* KALK: the project (what is saved) and the names of things. One project = one blob (4 KiB). */
#pragma once
#include <stdint.h>
#include <stddef.h>

#define NSTEP 16u
#define NPAT 4u                                 /* A B C D */
#define NMAIN 3u                                /* the main sequence: kick, snare, hat */
#define NSEC 3u                                 /* the second window: tie, pod, mod (own lengths) */
#define NLANE 6u
#define NVOICE 5u                               /* kick snare hat tie pod (the hat plays two voices: closed, open) */
#define NVP 16u                                 /* parameters per voice */
#define NFX 40u                                /* (0.2 had 24: the reverb and the reson delay came after) */
#define NFX02 24u
#define NTOR 24u                                /* (after the 0.3 release) tor[]: TORSION */
#define NFX2 16u                                /* (after 0.3) fx2[]: FOLLOW 0..3, PULP 4..11 */
#define NXY 64u                                 /* XFX motion: 64 points (4 bars of 16ths) */
#define NCHAIN 8u

enum { L_KICK, L_SNARE, L_HAT, L_TIE, L_POD, L_MOD };

/* a step: on, accent, open (hat only) */
#define ST_ON 1u
#define ST_ACC 2u
#define ST_OPEN 4u

/* voice parameters (the meaning of X1..X4 depends on the voice; kalk_ui.c names them) */
enum {
    VP_TUNE, VP_DECAY, VP_WAV, VP_GAIN,
    VP_CUT, VP_RES, VP_FTYPE, VP_PAN,
    VP_X1, VP_X2, VP_X3, VP_X4,
    VP_MODDST, VP_MODAMT, VP_ACC, VP_START,
};
enum { MD_OFF, MD_WAV, MD_PITCH, MD_DECAY, MD_CUT };

/* effects parameters, four to a page */
enum {
    FX_XTYPE, FX_X, FX_Y, FX_XAUTO,             /* XFX: effect, the XY pad, motion OFF / PLAY / SMOOTH */
    FX_DL, FX_DR, FX_DFB, FX_DSEND,             /* delay: left / right in 16ths, feedback, send */
    FX_DDAMP, FX_DWIDTH, FX_XMIX, FX_MODFX,     /* delay damping, width; XFX dry/wet; the mod lane on XFX */
    FX_FCUT, FX_FRES, FX_FMOD, FX_FTRK,         /* master filter: cutoff, resonance, mod lane depth, envelope follow */
    FX_EQLO, FX_EQMID, FX_EQHI, FX_EQAMP,       /* EQ: lo mid hi, saturation */
    FX_GAIN, FX_PITCH, FX_DIRT, FX_NORM,        /* out: volume, pitch (+-12), dirt, norm (the maximiser) */
    FX_RTIME, FX_RSIZE, FX_RDAMP, FX_RSEND,     /* reverb: RT60, room size, high damping, send from the mix */
    FX_RLOW, FX_RMOD, FX_RWIDTH, FX_RDLY,       /* reverb: low cut, modulation, width (0: mono), send from the delay */
    FX_DFREQ, FX_DRES, FX_DFTYPE, FX_DLO,       /* reson delay: the filter in the loop (LP BP HP), low cut going in */
    FX_DLFO, FX_DDMOD, FX_DFM, FX_DINV,         /* its LFO (synced), on the time (tape), on the cutoff; feedback inverted */
};
/* each voice's EXTRA page (vx[voice][]) */
enum { VX_GRAIN, VX_SPEED, VX_GSIZE };          /* kick, snare (samples): grain jitter, speed (64 = 1x), grain size */
enum { VX_808, VX_TONE, VX_COLOR, VX_SNAP };    /* hat: NOISE / 808 mode, its band passes' centre and balance, the attack */
enum { VX_FMA, VX_FMD, VX_DROP, VX_FMNZ };
enum { SN_CRUSH, SN_TOR, SN_DLY, SN_REV };      /* (after 0.8.1) snd[voice][]: the SEND page */      /* tie: FM envelope attack and decay (0: as before), pitch drop, noise FM */
/* fx2[] */
enum { F2_BEAT, F2_BATK, F2_BREL, F2_BSRC,      /* FOLLOW: amount (64: off), attack, release, source */
       F2_PLVL, F2_PLO, F2_PHI, F2_PDEC,        /* PULP: level (0: off), the tracker's range, decay */
       F2_PWAVE, F2_PTRIG, F2_PGLIDE, F2_PPAN }; /* PULP 2: wave, what strikes it, how fast it follows, pan */
enum { BS_MIX, BS_KICK, BS_KS, BS_DRUMS };
/* tor[]: TORSION (after boscomac's Bit Torsion: our own code). The first 12 are the ones ANIM can move (TA_ bits) */
enum { T_BITS, T_RATE, T_DRIVE, T_CUT, T_RES, T_NBP, T_FDBK, T_FOLD, T_CLIP, T_SPREAD, T_GATE, T_LEVEL, NT_ANIM,
       T_PRESET = NT_ANIM, T_BLEND, T_DEPTH, T_LEN, T_DENS, T_SEED, T_STEP, T_ANIM_LO, T_ANIM_HI };      /* FOLLOW's source (and PULP's trigger) */
enum { XF_THRU, XF_CRUSH, XF_BPF, XF_RING, XF_COMB, XF_REPEAT, XF_LPF, XF_HPF, XF_FOLD, XF_GATE, XF_PAN, XF_FLANGE,
       XF_CHOP, XF_SLICE, XF_FREEZE, XF_SPIN, XF_REFLEX, XF_PITCH, NXF };   /* (after 0.2: 0.2 has no type >= 12) */

typedef struct {
    uint8_t main[NPAT][NMAIN][NSTEP];           /* steps of A-D: ST_ bits */
    uint8_t sec[NSEC][NSTEP];                   /* tie pod mod steps: ST_ bits */
    int8_t val[NSEC][NSTEP];                    /* tie / pod: semitones -12..12; mod: 1..15 */
    uint8_t len, start;                         /* the main sequence's length 1..16 and its first step 0..15 */
    uint8_t slen[NSEC];                         /* tie pod mod: 1..16 */
    uint8_t stretch;                            /* bit per second-window lane: fit to the main length */
    uint8_t swing, half;                        /* 0..100 %; half tempo */
    uint8_t chain_len;                          /* 0: off; 2..8 bars */
    uint8_t chain[NCHAIN];                      /* the pattern sequence: 0..3 = A..D */
    uint8_t remix, rfreq, rshift, rlanes;       /* remix: variation 0 (off) ..127, how often, shift, which lanes */
    uint8_t bpm;                                /* 40..250 */
    uint8_t mute, solo;                         /* bit per lane */
    uint8_t vp[NVOICE][NVP];
    uint8_t fx[NFX];
    uint8_t xy[NXY][2];                         /* 255: no point here */
    /* (after 0.2) */
    uint8_t gate[NSTEP];                        /* the GATE lane: ST_ON = cut the sound on this step */
    uint8_t gmode, grate, gdepth, gsmooth;      /* OFF / PRE (before the effects) / POST; 1/8 1/16 1/32; how much; ramp */
    uint8_t r2depth, r2rate, r2shape;           /* RMX LFO: steps it pushes the play position, its cycle, its shape */
    uint8_t qz[4];                              /* SQUEEZE (QZ_...). Spare until 0.9, always 0: BARS 0 says "never set" */
    /* (after 0.3) */
    uint8_t vx[NVOICE][4];                      /* each voice's EXTRA page: kick, snare GRAIN; hat 808; tie FM ENV */
    uint8_t fx2[NFX2];                          /* more effects: FOLLOW (the beat-following low pass), PULP */
    /* (after 0.3, the release) */
    uint8_t tor[NTOR];                          /* TORSION: the animated distortion (T_...) */
    /* (after 0.8.1) */
    uint8_t snd[NVOICE][4];                     /* each voice's SEND page: CRUSH (0: off), into TORSION, DLY, REV (127: all) */
    uint32_t magic;                             /* PROJ_MAGIC: a valid project */
} project_t;
enum { GM_OFF, GM_PRE, GM_POST };
enum { QZ_BARS, QZ_ROLL, QZ_RISE, QZ_DROP };    /* SQUEEZE: 1..4 = 1 2 4 8 bars; the roll, the sweep, the gap and the impact */
static const uint8_t QZ0[4] = {3, 100, 100, 100};
/* a project from before SQUEEZE has zeros there: its defaults (nothing sounds until SEL + NOW) */
static void proj_qz_fix(project_t *t)
{
    uint32_t i;
    if (t->qz[QZ_BARS] >= 1u && t->qz[QZ_BARS] <= 4u) return;
    for (i = 0; i < 4u; i++) t->qz[i] = QZ0[i];
}
enum { R2_SINE, R2_TRI, R2_SAWUP, R2_SAWDN, R2_SQUARE, R2_RANDOM, R2_DRUNK, NR2 };
#define PROJ_MAGIC 0x4B4C4B31u                  /* "1KLK" */
_Static_assert(sizeof(project_t) < 4000u, "a project is one blob");

/* a project as 0.2 saved it (NFX02 effects): loaded, then given the new parameters' defaults */
typedef struct {
    uint8_t head[offsetof(project_t, fx)];      /* everything before fx: the same */
    uint8_t fx[NFX02];
    uint8_t xy[NXY][2];
    uint8_t pad[3];
    uint32_t magic;
} project02_t;

/* the layouts since 0.2 only grew at the end: a project as one of them saved it is the same up to a point, then its
 * magic. The 0.3 release (vx[] and fx2[] in, no tor[]) and step 4's build before it (commit 038db4a, neither) */
typedef struct { uint8_t head[offsetof(project_t, tor)]; uint32_t magic; } project03_t;
typedef struct { uint8_t head[offsetof(project_t, snd)]; uint32_t magic; } project08_t;   /* 0.4 .. 0.8.1: no SEND */
typedef struct { uint8_t head[offsetof(project_t, vx)]; uint32_t magic; } project_s4_t;
_Static_assert(sizeof(project03_t) == 628u, "the 0.3 release's layout as it was saved");
_Static_assert(sizeof(project_s4_t) == 592u, "step 4's layout as it was saved");
_Static_assert(sizeof(project08_t) == 652u, "0.4 .. 0.8.1's layout as it was saved");

/* such a project (n bytes of head) into t, which already holds the defaults */
static void proj_upgrade_head(project_t *t, const uint8_t *head, uint32_t n, uint32_t magic)
{
    uint32_t i;
    for (i = 0; i < n; i++) ((uint8_t *)t)[i] = head[i];
    t->magic = magic;
}

/* a 0.2 project into t, which already holds the defaults: everything 0.2 had is copied, the rest stays */
static void proj_upgrade02(project_t *t, const project02_t *o)
{
    uint32_t i;
    for (i = 0; i < sizeof o->head; i++) ((uint8_t *)t)[i] = o->head[i];
    for (i = 0; i < NFX02; i++) t->fx[i] = o->fx[i];
    for (i = 0; i < NXY; i++) { t->xy[i][0] = o->xy[i][0]; t->xy[i][1] = o->xy[i][1]; }
    t->magic = o->magic;
}
