#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

Writes the formula to entry.txt (UTF-8, 1-1000 chars per the gate).
Pure stdlib. Deterministic: the same fixed text on every run.
No wall-clock, no randomness, no network, no file reads.
"""

import os
import sys

ENTRY = """MILO FORMULA — paste LOCK verbatim in every scene prompt; change only [SCENE].

LOCK: Milo, ginger-orange tabby, short fur, white chest patch, green eyes, pink nose, white tail tip, kitten proportions (head 1/3 body), 3D Pixar style, rim light.

SCENES (24fps, 1280x720, 35mm, seed 7701 fixed):
1 Rainy street: Milo under awning, rain streaks, dolly-in, teal-blue night.
2 Puddle: rippling reflection, low angle, amber lamp.
3 Lantern shop: warm window glow, close-up, paw reaches.
4 Lantern lights: amber flare fills frame, slow orbit, hum swells.
5 Glow finale: Milo curled by lantern, wide, rain fades.

SOUND LOCK: rain loop -18dB always; lantern hum 220Hz sine + warm pad -24dB; music-box, C major, 72BPM; no dialogue, only purr/meow.

CHAIN: board > animatic (timing + hum sync) > keyframes (Midjourney --ar 16:9 --s 250) > video (Kling 2.1, CFG 7, steps 50, motion 5) > grade (DaVinci: teal shadows #1B3A4B, amber highlights #FFB347) > mix (Audacity) > QC: check shots vs LOCK, reject drift."""


def main():
    if not (1 <= len(ENTRY) <= 1000) or not ENTRY.strip():
        print("entry length %d out of gate (1-1000)" % len(ENTRY),
              file=sys.stderr)
        return 1
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    path = os.path.join(outdir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
