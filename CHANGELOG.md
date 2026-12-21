# Changes

What each version of KALK adds and fixes, newest first. When a version is tagged, the release workflow puts its
section here at the top of its GitHub release (`tools/release_notes.py`). Before tagging 0.9, rename "Coming in 0.9"
to "0.9".

## Coming in 0.9

On `main`, not released and not tested on an FM-1 yet.

New
- **SEND page** (after EXTRA, every voice): CRUSH for this voice alone, and how much of it TORSION, the delay and the
  reverb hear. A dry kick under a delayed snare, a hat crushed but out of the reverb. Projects saved before 0.9 load
  with every voice sending all and CRUSH off.
- **SEL + FX**: every effect off in one press (XFX, TORSION, delay, reverb and PULP to 0, XFX motion off); the pattern,
  FILTER, EQ and OUT stay. Again, while they're all still off: back as they were.
- **SQUEEZE** (SEL + NOW): a build and a drop in one press. For 1, 2, 4 or 8 bars the snare rolls faster and a high pass
  climbs under a swell of noise; the last beat is silent; then the beat drops back with a sub boom and a crash. SEL + NOW
  again lets go. A pattern picked meanwhile waits for the drop. Its page is REMIX's fourth (BARS, ROLL, RISE, DROP).
  Older projects load with it at 4 bars; it does nothing until you press it.

Changed
- SEL + FX no longer steps back an FX group; SELECT reaches every page.

## 0.8.1

**Runs on a real FM-1** (tested by ShadyBaklawa): installed from the official V15 and from an earlier KALK, and back
to V15; saves survive a power cycle; GLOBAL CPU about 32 %. On the FM-1 Firmware Hub.

Changed
- Identity FM-1_846, KALK's own on the Firmware Hub (FM-1_933 was in another firmware's range). A newer KALK updates
  in place.
- The installers resume any Felucca-family loader.

## 0.8

New
- A one-file installer page: open `kalk-X.Y-installer.html` in Chrome or Edge, connect the FM-1, press Install.
  Nothing to host, nothing to install.
- `fmhub.json` for the FM-1 Firmware Hub.

## 0.7

Changed
- A dark / techno / glitch sample bank, all synthesised by `tools/gen_vogel.py` (CC0): 909-ish kicks, claps and hats,
  rumble, drive, metal combs, crush, stutters, chord stabs, acid, bleeps.
- The eight kits remade around it: CLASSIC, 909, DARK, RUMBLE, INDUSTR, ACID, GLITCH, LO-FI.

## 0.6

New
- Each empty slot loads as the demo with its own kit.
- **SEL + HOME** rolls a random kit; **SEL + GLO** swaps back to the kit before.

## 0.5

Changed
- The panel reorganised so it can be played by hunch: K1 to K4 along the bottom as they sit on the FM-1, where you
  are along the top.
- FX in seven groups in the order you reach for them (XFX, TORSION, FILTER, DELAY, REVERB, PULP, MASTER); on each
  effect's first page K4 is how much of it, 0 off.
- XFX's X and Y are named for the chosen effect. A voice's pages in one order: SOUND, FILTER, SHAPE, MOD, EXTRA, LANE.

## 0.4

New
- **TORSION**, an animated distortion on the drum mix after boscomac's Bit Torsion (our own code): crush, fold,
  clip, a howling filter, and a seeded step sequence that moves any of its 12 knobs (TOR ANIM, white keys).

## 0.3

New
- Metal reverb (REVERB, REVERB 2) and a tape-style reson delay (RESON, TAPE LFO).
- Glitch remix: the remix LFO and the GATE lane.
- XFX glitch effects: CHOP, SLICE, FREEZE, SPIN, REFLEX, PITCH.
- KICK and SNARE GRAIN / SPEED; the hat's 808 mode; the tie's FM ENV (EXTRA pages).
- FOLLOW, a low pass that follows the beat; PULP, a percussion oscillator that plays at your drums' pitch.

## 0.2

The first release: a beat composer after the workflow of Limelite (Reaktor). Five voices (KICK, SNARE, HAT, TIE,
POD) with 16 synthesised sounds and 8 samples each, the lime-slice screen, patterns A-D, the remix and NOW, XFX with
recorded motion, MIDI in, clock and hits out.
