#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
"""A release's notes: the tagline, its section of CHANGELOG.md, then the files and how to install them.

  python3 tools/release_notes.py v0.9 > notes.md
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def section(version):
    out, on = [], False
    for line in (ROOT / "CHANGELOG.md").read_text(encoding="utf-8").splitlines():
        m = re.match(r"^## +v?(\S+)\s*$", line)
        if m:
            if on:
                break
            on = m.group(1) == version
            continue
        if on:
            if line.strip() in ("New", "Changed", "Fixed", "Removed"):
                line = f"**{line.strip()}**"
            out.append(line)
    return "\n".join(out).strip()


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    v = sys.argv[1].lstrip("v")
    body = section(v) or "_No CHANGELOG.md section for this version._"
    print(f"""# KALK {v}

A beat composer for the M-VAVE FM-1, after the workflow of Native Instruments' Limelite (Reaktor). An independent \
work: no code, samples or artwork of Limelite are in it.

{body}

Manual: [README](https://github.com/ShadyBaklawa/kalk-fm1/blob/v{v}/README.md) · \
all changes: [CHANGELOG.md](https://github.com/ShadyBaklawa/kalk-fm1/blob/v{v}/CHANGELOG.md)

## Install
- **The easy way:** [KALK on the FM-1 Firmware Hub](https://thefirmwarehub.com/firmware/kalk/): press **Install** \
in Chrome or Edge with the FM-1 on USB.
- **From this release:** `kalk-{v}.fwsc`. Make a one-file installer page from it with \
`python3 tools/make_installer.py kalk-{v}.fwsc {v} kalk-{v}-installer.html`, or install from a terminal with \
`python3 tools/fm1_install.py kalk-{v}.fwsc`.

**If it does not start:** hold OCT− while switching on (USB rescue). **Back to stock:** the Hub's *Back to official \
V15*. Identity FM-1_846: a newer KALK updates in place. GPL-3.0, built on Dinghy, Felucca and SLOOP.""")



if __name__ == "__main__":
    main()
