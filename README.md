<p align="center"><img src="docs/brand/kalk-banner.png" alt="KALK in the firmware's own screen font and lime, the lime-slice screen as it plays, and the demo's sound as six traces in the lanes' colours" width="900"></p>

# KALK

<h3 align="center">⬇&nbsp; <a href="https://thefirmwarehub.com/firmware/kalk/">Install from the Firmware Hub</a> &nbsp;·&nbsp; 📖&nbsp; <a href="#contents">Read the manual</a> &nbsp;·&nbsp; 💾&nbsp; <a href="https://github.com/ShadyBaklawa/kalk-fm1/releases/latest/download/kalk.fwsc">Download the .fwsc</a> &nbsp;·&nbsp; 🔊&nbsp; <a href="https://shadybaklawa.github.io/kalk-fm1/">Listen</a></h3>

**A beat composer for the M-VAVE FM-1**, after the workflow of Native Instruments' *Limelite* (Reaktor). Switch it
on, press PLAY: four demo patterns (house, broken, electro, half time) and eight kits, ready to bend.

- **Five voices:** KICK, SNARE, HAT, TIE (an FM tone) and POD (a struck perc), each with 16 synthesised sounds and
  8 dark / techno / glitch samples. **SEL + HOME** rolls a whole new kit.
- **Sequence:** patterns A-D and chains, a second window of lanes that loop on their own lengths, 127 remixes, a remix
  LFO that pushes the playhead around, and a gate lane that chops the mix.
- **Effects:** an XY effect with 18 types whose moves you can record, TORSION (an animated crusher), a filter that
  follows the beat, a tape-style reson delay, a reverb, PULP (a percussion oscillator that plays at the pitch of your
  drums), an EQ and a maximiser.
- 8 save slots, MIDI in and out, clock sync.

*Kalk* is lime, the stone. KALK is an independent work: no code, samples or artwork of
Limelite are in it. Every sound is synthesised here (CC0).

<p align="center"><img src="docs/showcase/kalk-screens.png" alt="Twelve KALK screens from the real firmware: KICK and TIE sound pages, a kit, SEQ MAIN, a chain, the remix, the gate lane, XFX, recording motion, TORSION, TOR ANIM and PULP" width="900"></p>
<p align="center"><img src="docs/showcase/kalk-live.gif" width="320" alt="KALK's screen while the showcase plays: patterns A to D, the slice turning, the peel purple while the remix plays"></p>
<p align="center"><sub>Every screen above is the real firmware, run on a computer by <code>tools/make_showcase.py</code>.</sub></p>

**The screen is a lime slice.** Six rings, one a lane: KICK outside, then SNARE, HAT, TIE, POD, MOD. Each ring is cut
into as many wedges as its lane has steps, so a 5-step POD visibly turns against a 16-step kick. Lit wedges are steps,
a white edge an accent, a hollow wedge an open hat; the selected lane glows. The peel is the playhead's track, purple
while the remix plays. The pattern sits in the middle. Along the bottom the four knobs, K1 to K4 left to right as they
sit on the panel: each one's name, value and a bar. Along the top the slot, where you are (or a message) and the tempo.

> **Status: 0.8.1, runs on a real FM-1.** Installed from the official V15 and from an earlier KALK, and back to V15
> again; saves survive a power cycle; GLOBAL CPU about 32 %. Everything below is also tested on the host (the real
> firmware source, compiled for a computer: sound, screen, keys, MIDI). Still a 0.x pre-release: the way back to the
> official firmware is always one install away (below).
>
> **Coming in 0.9** (on `main`, not released or tested on an FM-1 yet): the [SEND page](#the-send-page-coming-in-09)
> **SEL + FX** (every effect off) and [SQUEEZE](#squeeze-coming-in-09) (a build and a drop in one press). They're marked *0.9* below. See [CHANGELOG.md](CHANGELOG.md).

<p align="center"><img src="docs/signal-flow.png" alt="Signal flow: five voices (KICK, SNARE, HAT, TIE, POD), each WAV, envelope, filter, gain and pan (and, coming in 0.9, a SEND page) into the stereo mix; then PULP, the gate lane before the effects, TORSION, XFX, FILTER with FOLLOW, EQ, the delay, the reverb, OUT and the gate lane after the effects, to headphones and USB audio" width="900"></p>

## Contents

[Install](#install) · [The first five minutes](#the-first-five-minutes) · [The panel](#the-panel) ·
[The voices](#the-voices) · [Kits](#kits) · [The sequence](#the-sequence) · [The effects](#the-effects) ·
[MIDI](#midi) · [If something goes wrong](#if-something-goes-wrong) · [Build](#build) · [Credits](#credits) ·
[Changes](CHANGELOG.md)

## Install

**The easy way:** [KALK on the FM-1 Firmware Hub](https://thefirmwarehub.com/firmware/kalk/): press **Install**,
in **Chrome or Edge**, with the FM-1 on USB. Every new release shows up there by itself.

**The installer page:** `kalk-X.Y-installer.html` works opened from a file in **Chrome or Edge**: connect the FM-1 by
USB, press **Install** and allow MIDI. The firmware is inside the page. Make one from a release's `.fwsc` with
`python3 tools/make_installer.py kalk-X.Y.fwsc X.Y kalk-X.Y-installer.html` (Python 3, nothing else to install).
It's Felucca's web installer code, trimmed for KALK.

**The newest test build** (from `main`, not a release, maybe not tested on an FM-1 yet):
[shadybaklawa.github.io/kalk-fm1/test](https://shadybaklawa.github.io/kalk-fm1/test/), the same installer page.

From a terminal instead: `pip install mido python-rtmidi`, then `python3 tools/fm1_install.py kalk-X.Y.fwsc`.

If it does not start: hold **OCT-** while switching on (USB rescue), and install another firmware (Felucca's web
installer, or M-VAVE's official V15: the [FM-1 Firmware Hub](https://thefirmwarehub.com)'s *Back to official V15*).

## The first five minutes

1. The first time, KALK starts on slot 1 with the demo. Press **PLAY**.
2. Switch patterns with the black keys **G#4 A, A#4 B, C#5 C, D#5 D** (they change at the end of the bar).
3. Pick a lane with a black key (**F#3** KICK, **G#3** SNARE, **A#3** HAT, **C#4** TIE, **D#4** POD) and tap the
   **white keys**: they are its 16 steps. Hold one for an accent.
4. Hold **F#5 (NOW)**: the remix plays while you hold it.
5. **SEL + HOME**: a random kit. Don't like it? **SEL + GLO** takes you back.
6. Other kits: stop, turn **PRESETS** to 2..8 and press **SEL + SAVE** (909, DARK, RUMBLE, INDUSTR, ACID, GLITCH, LO-FI).
7. **FX** opens the effects (XFX, the first time): K1 picks the effect, K2 and K3 move it, **K4 is how much**
   (0 is off). FX again: the next group; on each one's first page K4 is again how much.
8. **SAVE** (stopped) keeps it all in the slot; KALK starts on the last slot you used.

## The panel

```
 black keys   F#3 KICK  G#3 SNARE  A#3 HAT  |  C#4 TIE  D#4 POD  |  F#4 MOD  G#4 A  A#4 B  |  C#5 C  D#5 D  |  F#5 NOW
 white keys   the 16 steps of the selected lane
```

| | |
| --- | --- |
| **white key** | tap: step on / off. Hold (350 ms): accent. **SEL** + tap on HAT: open hat. On REMIX > GATE and TORSION > ANIM the white keys do that page's job (the top line says so) |
| **TIE / POD / MOD step** | hold it and turn **K1** (it shows NOTE / VAL): its value (TIE, POD: -12..+12 semitones; MOD: 1..15) |
| **lane key** | choose the lane (stopped: you hear it); you stay on the page you're on. **OCT- / OCT+**: previous / next lane |
| **A B C D** | the pattern: playing, it changes at the end of the bar. Hold one and press another: copy |
| **NOW** (F#5) | the remix, while held. **SEL + NOW** (*0.9*): [SQUEEZE](#squeeze-coming-in-09), a build and a drop; again: let it go |
| **PLAY** | start / stop. With MIDI clock (GLOBAL > SYNC MIDI): START / STOP from the clock, KALK follows its tempo and phase |
| **REC** | XFX pages: record your K2 / K3 moves (X / Y) over 4 bars; XFX MOTION > PLAY plays them back. SEL + REC: forget it. Holding a lane key: clear that lane. REMIX page: NOW on / off; its SQUEEZE page: SQUEEZE |
| **HOME** | the selected lane's SOUND page. **SEL + HOME**: a random kit (see below); **SEL + GLO**: swap back to the kit before |
| **EDIT** | the selected lane's pages: SOUND, FILTER, SHAPE, MOD, EXTRA, SEND (*0.9*), LANE (again: next; SEL + EDIT: back) |
| **FX** | the effects. Again: the next group (XFX, TORSION, FILTER, DELAY, REVERB, PULP, MASTER). **SEL + FX** (*0.9*): every effect off (each one's amount to 0, XFX motion off; the pattern, FILTER, EQ and OUT stay). Again, while they're all still off: back as they were |
| **SEQ, ARP** | sequence, remix (again: next page; SEL + it: back). **GLO**: global, with the CPU meter |
| **SELECT** | every page of the section, one by one. **K1-K4**: the four values along the bottom. **ALGORITHM**: tempo. **PRESETS**: the project slot (1-8) |
| **SAVE** | save the project to the slot (stopped). **SEL + SAVE**: load it; an empty slot loads the demo with that slot's own kit |
| **ENV / LFO** | mute / solo the selected lane |

## The voices

All five have TUNE, DECAY, WAV (SYN 1..16: synthesised; then 8 samples by name), GAIN, CUT, RES, FILT (LP / BP / HP), PAN, ACC (how much softer an
unaccented hit is), MOD> and MOD (where the mod lane goes: WAV, PITCH, DECAY or CUT, and how much), and four of their own:

| | X1 | X2 | X3 | X4 | START |
| --- | --- | --- | --- | --- | --- |
| **KICK** | SAT | CLICK | SWEEP (the pitch drop's time) | HOLD | skips into the attack |
| **SNARE** | SAT | SNAPPY | FLAM | HOLD | softens the body |
| **HAT** (DECAY: closed) | OP DEC (open) | LINK: closed and open choke each other | NOISE | HOLD | |
| **TIE** (FM tone) | FM | RATIO (the modulator) | PORT (glide) | ATTACK | NOISE |
| **POD** (a struck tone) | ZAP | ZAPDEC | NOISE | HOLD | |

### The samples (WAV 17..24)

| | |
| --- | --- |
| KICK | K909, RUMBLE, DEEPKK, DISTKIK, TAPEKIK, BOXKIK, INDKIK, GLTCHKK |
| SNARE | CLAP9, DRKCLAP, SN909, RIMSHT, METLSN, DISTSN, GLTCHSN, STATIC |
| HAT (closed / open) | HAT909, DRKHAT, TICK, SIZZLE, RIDE, GLTCHHT, BITHAT, CRSHCYM |
| TIE (tuned to A, pitched by its steps, glides) | STAB, DUBSTB, ACIDPL, REESE, FMBELL2, SUBTONE, METALT, GLTCHTN |
| POD (ZAP bends them) | LASER, GLTCH1, CLICK, BLEEP, DATA, COWDRK, RATCHT, SCRATCH |

A sample plays through the voice's filter, SAT, pitch and envelope: DECAY holds it for half its time, then releases
(Limelite's hold and release); START skips into it. Since 0.7 the bank is dark / techno / glitch, all synthesised
here by `tools/gen_vogel.py` (909-ish kicks, claps and hats, rumble, drive, metal combs, crush, stutters, chord stabs,
acid, bleeps). CC0 1.0: `assets/samples-cc0/ATTRIBUTION.txt`. (Up to 0.6 it held some CC0 recordings from Versilian
Studios' [VCSL](https://github.com/sgossner/VCSL); `tools/gen_vogel.py` still lists those older candidates.)
`tools/gen_samples.py` rebuilds the banks (8-bit mu-law, in the app's flash); `python3 tools/gen_vogel.py` renders
the synthesised candidates to `build/vogel/` to audition.

### Kits

Each of the 8 slots starts, while it's empty, as the demo with its own kit (the WAV of KICK, SNARE, HAT, TIE, POD).
Turn PRESETS to a slot and press SEL + SAVE: the top line names the kit.

| Slot | Kit | KICK | SNARE | HAT | TIE | POD |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | CLASSIC (KALK's first sound) | SYN 1 | SYN 2 | SYN 1 | SYN 3 | SYN 1 |
| 2 | 909 | K909 | CLAP9 | HAT909 | STAB | COWDRK |
| 3 | DARK | TAPEKIK | DRKCLAP | DRKHAT | REESE | CLICK |
| 4 | RUMBLE | RUMBLE | SN909 | TICK | SUBTONE | RATCHT |
| 5 | INDUSTR | INDKIK | METLSN | SIZZLE | METALT | SCRATCH |
| 6 | ACID | DISTKIK | DISTSN | RIDE | ACIDPL | LASER |
| 7 | GLITCH | GLTCHKK | GLTCHSN | GLTCHHT | GLTCHTN | GLTCH1 |
| 8 | LO-FI | BOXKIK | STATIC | BITHAT | FMBELL2 | DATA |

<p align="center"><img src="docs/showcase/kalk-kits.png" alt="The 8 starter kits as cards: each name, its slice, its five sounds in the lanes' colours, three seconds of it playing the demo and its spectrum" width="900"></p>
<p align="center"><sub>Each card is the kit playing the demo in the real firmware (<code>tools/make_kits.py</code>).</sub></p>

**SEL + HOME** rolls a random kit, playing or not: every voice gets a new WAV (half the time a sample), TUNE, DECAY,
filter and its own four knobs, within ranges that keep it a drum kit. The levels, patterns, MOD lane, effects and
EXTRA pages stay. **SEL + GLO** swaps back to the kit before the last roll (press it again to swap forward). Like any
change, SAVE keeps it.

### The EXTRA page (after MOD; then SEND in 0.9, and TIE's and POD's LANE)

| | K1 | K2 | K3 | K4 |
| --- | --- | --- | --- | --- |
| **KICK**, **SNARE**: GRAIN (on the samples) | GRAIN: each grain starts up to ~200 ms further on (OFF: none) | SPEED: how fast the sample goes by, 0-198 % (100 %: as recorded); the pitch stays | SIZE: the grains, 5-86 ms | |
| **HAT**: 808 (on the synth hats) | 808: NOISE (as before) or 808: the six squares through two band passes, ~3.4 and ~7.1 kHz | TONE: moves both, about +-1.3 octaves | COLOR: from the low band to the high | SNAP: a sharper start |
| **TIE**: FM ENV (a richer FM drum) | FM ATK: the FM fades in (OFF: struck) | FM DEC: the FM's own decay (AUTO: from DECAY) | DROP: starts up to 3 octaves above and falls to the note | NOISFM: noise into the modulator |

At GRAIN OFF and SPEED 100 % the sample plays as before. A project saved by 0.2 or 0.3 loads with the EXTRA pages at rest.

### The SEND page (coming in 0.9)

On `main`, not in 0.8.1 yet. After EXTRA, on every voice:

| K1 | K2 | K3 | K4 |
| --- | --- | --- | --- |
| CRUSH: this voice alone, fewer bits and fewer samples (OFF: none) | TOR: how much of it TORSION hears | DLY: how much of it goes into the delay | REV: how much of it goes into the reverb |

At 127 a voice is all in, at OFF it's left out: a dry kick under a delayed snare, a hat crushed but out of the reverb.
TORSION, the delay and the reverb still run once, on what the voices send them, and their own K4 sets how much of
each you hear. A voice left out of TORSION, DLY and REV comes out exactly as it would with those effects off. XFX,
FILTER and EQ still work on the whole mix (what a voice keeps out of DLY and REV goes through them too, near enough;
XFX's glitches can let a little through). A project saved before 0.9 loads with every voice sending all and CRUSH
off, so it sounds as it did.

## The sequence

- **Main**: KICK, SNARE, HAT in patterns A-D. SEQ > MAIN: LEN 1-16, START, SWING, HALF (half tempo).
- **Second window**: TIE, POD, MOD each loop on their own length (SEQ > LANES, or the lane's LANE page: LEN, STRTCH). STRTCH fits a
  lane to the main length: a lane of 3 plays 3 even steps across the bar.
- **Chain**: SEQ > CHAIN: 2-8 bars of A-D in any order (SLOT, PATT).
- **Remix** (ARP): REMIX 1-127 picks a variation of the main lanes (turned, backwards, half and double time, stutters,
  beats shuffled, holes, scattered); EVERY plays it every 8th / 4th / 2nd / every bar; SHIFT moves its start; LANES
  which of K S H it touches. NOW plays it while held.
- **Remix LFO** (ARP again): DEPTH 0-15 steps that an LFO pushes the play position of the main lanes ahead or back
  (steps get skipped, repeated, played backwards); RATE 1/4 bar .. 8 bars; SHAPE SINE, TRI, SAW UP, SAW DN, SQUARE,
  RANDOM (a new jump every step), DRUNK (a step at a time); LANES as above. DEPTH 0: off.
- **MOD lane** (F#4): makes no sound. Its steps (VAL 1-15: hold a step, turn K1) move something else: a voice's
  MOD page (MOD> WAV, PITCH, DECAY or CUT, and MOD for how much and which way), FILTER > MOD, or XFX MOTION > MOD>FX.
  Nothing listens to it until you set one of these.
- **Gate** (ARP a third time): a 16-step lane that cuts the sound on its steps, while playing. On this page the white keys
  are its steps and the inner ring shows them in red. GATE: OFF, PRE FX (the echoes and the reverb ring on through the
  cuts) or POST FX (hard cuts); RATE 1/8, 1/16 or 1/32 (the 16 steps then run twice a bar: stutters); DEPTH (how much
  it cuts); SMOOTH (the edge: 0 clicks, higher is softer).

### SQUEEZE (coming in 0.9)

**SEL + NOW** while it plays: from the next bar the lime gets squeezed. The snare rolls, 1/4 then 1/8, 1/16, 1/32, louder
and higher; a high pass and a swell of noise climb and take the low end away; the last beat is silent; then everything
drops back on the one, with a sub boom and a crash. The slice goes flat, its core counts the beats down, and the juice
flies on the drop.

- **SEL + NOW again** (before the drop): let go. The beat is straight back, no drop. From stopped, SEL + NOW starts with the
  build.
- **Pick a pattern while it builds** and it waits for the drop (with the chain off).
- Your patterns are never changed. Mute the snare and it doesn't roll; the remix keeps off the drop's bar (unless you hold
  NOW).
- Its page is the last of REMIX (ARP a fourth time); REC there does the same as SEL + NOW. BARS: 1, 2, 4 or 8. ROLL: the
  snare roll (0: the pattern's own snare plays on). RISE: how far the high pass climbs, how much noise. DROP: the boom and
  the crash; 0: no silence and no impact, it just comes back.

## The effects

The effects work on the whole mix (each voice has its own filter, SAT, pan, EXTRA page, and, from 0.9, a SEND page for how much of it TORSION, the delay and the reverb hear). FX's pages come in
seven groups, in the order you'd reach for them; FX jumps to the next group. On each effect's first
page **K4 is how much of it, and 0 is off** (XFX MIX, TORSION BLEND, FOLLOW BEAT, DELAY SEND, REVERB SEND, PULP LEVEL).

| Group | Page | K1 | K2 | K3 | K4 |
| --- | --- | --- | --- | --- | --- |
| XFX | XFX | the effect | X: named for the effect | Y: named for the effect | MIX (dry / wet; OFF: off) |
| | XFX MOTION | MOTION: OFF, PLAY, SMOOTH | MOD>FX: the mod lane GATEs XFX, sets its MIX or its X | | |
| TORSION | TORSION | PRESET: WARM, LO-FI, RADIO, HOWL, GRID, RUBBER, SHRED, GHOST (sets the knobs; the SEED stays) | DRIVE | LEVEL (64: 1x) | BLEND (OFF: off) |
| | TOR CRUSH | BITS (16 .. 2) | S.RATE (the sample rate it holds to) | FOLD | CLIP |
| | TOR FILTER | CUTOFF | RES | NOT>BP (from a notch to a band pass) | FDBK (the end back into the filter: it howls) |
| | TOR ANIM | DEPTH (how far ANIM moves them, under or over the knob) | LENGTH (1-64 steps) | DENSTY (how many steps bring a new value) | SEED (which random sequence: the same every time) |
| | TOR MORE | SPREAD (stereo from mono) | N.GATE (a noise gate: shuts under it) | STEP (1/32 .. 1/4) | |
| FILTER | FILTER | CUT | RES | MOD (the mod lane) | TRK (follows the level) |
| | FOLLOW | SOURCE: MIX, KICK, K+SN, DRUMS | ATTACK | RELEAS | BEAT: the beat moves CUT: over 0 the hits open it, under 0 they close it (0: off) |
| DELAY | DELAY | L (16ths; 0: CHORUS, ~8 ms) | R (16ths; 0: CHORUS) | FDBK | SEND |
| | DELAY 2 | DAMP | WIDTH (cross feedback: ping-pong) | INVERT (the feedback) | |
| | RESON | FREQ (the filter in the echoes' loop) | RES | FILT (LP, BP, HP) | LO CUT (going in) |
| | TAPE LFO | LFO (1/16 .. 4 bars, synced; L and R a quarter apart) | DMOD (on the time: wobble, or a flanger at 0) | FM (on the cutoff) | |
| REVERB | REVERB | TIME (RT60 0.12-21.6 s) | SIZE | DAMP (the highs die first) | SEND (from the mix) |
| | REVERB 2 | LOW (cuts the lows going in: keeps the kick dry) | MOD (wobble, for a metallic shimmer) | WIDTH (0: mono) | DLY>RV (the echoes into the reverb) |
| PULP | PULP | LO HZ | HI HZ (the pitch it listens for) | DECAY | LEVEL (OFF: off) |
| | PULP 2 | WAVE (sine, triangle, square) | TRIG: what strikes it: MIX (its onsets), KICK, K+SN, DRUMS | GLIDE (how fast it follows the pitch) | PAN |
| MASTER | EQ | LO | MID | HI | AMP |
| | OUT | GAIN | PITCH (+-12, all voices) | DIRT | NORM (the maximiser) |

On TOR ANIM the screen shows TORSION's first 12 knobs as boxes, one per white key: a key turns its box orange, and ANIM
moves it.

The delay is a tape-style reson delay: with RESON and TAPE LFO at rest it is the plain delay, and once the filter is in,
the echoes are soft-limited, so high RES and FDBK ring and sing rather than clip.

The reverb is a feedback network of four lines with four diffusers before it, at half rate. With both its sends at 0
it switches itself off once its tail has died away. Projects saved by 0.2 load with the reverb off.

XFX: THRU, CRUSH (BITS, S.RATE), BPF, LPF, HPF (CUTOFF, RES), RING (FREQ, WOBBLE), COMB (TIME, FDBK), REPEAT (LENGTH;
REPEAT on over the middle), FOLD (DRIVE, BIAS), GATE, PAN, FLANGE (RATE, DEPTH; tempo synced), and the glitch ones,
synced to the bar while playing (K2 and K3 show their names):

| XFX | X | Y |
|---|---|---|
| CHOP | LENGTH: how much of each 16th sounds (4 % .. all) | SHAPE: the cut's, curved, straight, held |
| SLICE | SIZE: 1/32, 1/16, 1/8 | PATTRN: one of 16 patterns of slices that play the last one backwards |
| FREEZE | LOOP: OFF (listening), then the last 1/64 .. 1/4 | SPEED: under 0 slows to a stop; over: speeds up |
| SPIN | SPEED: a rotating speaker, 1/16 .. 1 bar a turn | DEPTH (Doppler and level, L and R opposite) |
| REFLEX | CUTOFF: a resonant low pass, L and R swept in mirror, a beat a cycle | RES |
| PITCH | GRAIN: 12 .. 92 ms | PITCH: -12 .. +12 semitones |

PULP is LIME.lite's Automatik Perc: a percussion oscillator struck by the drums that plays at the pitch it hears
them at (between LO and HI), before the effects.

TORSION is an animated distortion after boscomac's Bit Torsion (Reaktor): its behaviour, our own code. On TOR ANIM the
white keys 1-12 pick which of BITS, S.RATE, DRIVE, CUTOFF, RES, NOT>BP, FDBK, FOLD, CLIP, SPREAD, N.GATE, LEVEL a random
step sequence moves (their boxes turn orange); it repeats every LENGTH steps, and a SEED always gives the same one, so a
project sounds the same when loaded again. Projects saved by 0.2 or 0.3 load with TORSION off.

Only the chosen XFX runs; SLICE, FREEZE and PITCH use REPEAT's buffer, so they cost no memory.

## MIDI

In (USB and the TRS jack), on CHAN (OMNI or 1-16): 36 kick, 38 / 40 snare, 42 / 44 closed hat, 46 open hat, 39 pod,
48-72 tie (60 = its pitch); velocity 100 and up is an accent. Clock, START, CONTINUE, STOP with SYNC MIDI. Out (OUT ON):
every hit as a note on channel 10 (or CHAN).

## If something goes wrong

| What you see | What to do |
| --- | --- |
| No sound | Check ENV (mute) and LFO (solo) on the selected lane, and each effect's K4: on its first page 0 is off. With GLOBAL > SYNC MIDI, START and STOP come from the MIDI clock |
| Too quiet or too loud | FX > MASTER > OUT: GAIN, and NORM (the maximiser) |
| A kit you liked is gone | SEL + GLO right after a random kit swaps back. SAVE (stopped) keeps everything in the slot |
| It drones on silence | TORSION's HOWL and SHRED presets can drone with nothing coming in: turn BLEND down or pick another preset |
| The FM-1 doesn't start KALK | Switch off, hold **OCT-** and switch on (USB rescue), then install again from the Hub |
| You want M-VAVE's firmware back | The Hub's *Back to official V15*. KALK's projects stay in their own area |
| You want another community firmware | Go back to V15 first, then install it from its own page |

## Build

Linux x86-64 (macOS / Windows: Docker or WSL), Python 3 with Pillow, the JieLi toolchain and three files of the AC79
SDK, as for every FM-1 firmware of this family:

```sh
tools/get_toolchain.sh
git clone --depth 1 --branch AC79NN_SDK_V1.2.1_2023-12-13 https://gitee.com/Jieli-Tech/fw-AC79_AIoT_SDK.git ~/fw-AC79_AIoT_SDK
./build.sh                       # -> build/kalk.fwsc (identity FM-1_846)
./build.sh --release 0.1         # -> build/kalk-0.1.fwsc (FM-1_846 too: a newer KALK updates in place)
```

Or push to GitHub: `.github/workflows/release.yml` builds it with the Firmware Hub's attested workflow
([zvenson/fm1-build](https://github.com/zvenson/fm1-build)).

Without the toolchain, on any computer with a C compiler:

```sh
sh tests/run_host_tests.sh       # the voices, the demo, MIDI, the panel: build/host/*.wav and screens
sh tests/run_host.sh tests/scripts/showcase.txt   # a minute of KALK -> build/host/kalk.wav
python3 tools/gen_tables.py      # after changing a table's range
```

The source: `firmware/src/kalk.c` (the panel, the screen, the project), `kalk_voice.c`, `kalk_seq.c`, `kalk_fx.c`,
`kalk_dsp.h`, `kalk_model.h`. What the platform gives: [docs/API.md](docs/API.md); the chip's rules:
[docs/RULES.md](docs/RULES.md). The GLOBAL page shows the audio render's CPU share on the device.

## Credits

Built on [Dinghy](https://github.com/zvenson/dinghy) (zvenson), on the platform of
[Felucca](https://github.com/hugelton/Felucca) (Leo Kuroshita, Hügelton Instruments) and
[SLOOP](https://github.com/isod89/sloop-fm1) (isod89). GPL-3.0-only; who made what: [LICENSING.md](LICENSING.md).
