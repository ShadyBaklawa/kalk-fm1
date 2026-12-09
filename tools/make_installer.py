#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
"""Make KALK's one-file installer: web/installer.html with the update code (web/fm1pkg.js, web/fm1ota.js, from
Felucca's web installer) and the package itself inside it, so the page works opened straight from the file in
Chrome or Edge (Web MIDI), with nothing to host.

  tools/make_installer.py PACKAGE.fwsc VERSION OUT.html
"""
import base64
import hashlib
import json
import re
import sys
from pathlib import Path

WEB = Path(__file__).resolve().parent.parent / "web"
BLOCKS, BLK, KEEP = 20, 0x30, 0x2F


def product_of(raw):
    return "".join(chr((m - i - 1) & 0xFF) for i in range(BLOCKS) if (m := raw[i * BLK + KEEP]) != 0x7D)


def strip_module(src):
    return re.sub(r"^import .*?;\n", "", re.sub(r"^export\s+", "", src, flags=re.M), flags=re.M)


def main(pkg, version, out):
    raw = Path(pkg).read_bytes()
    product = product_of(raw)
    if not re.fullmatch(r"FM-1_\d{3,8}", product):
        sys.exit(f"{pkg}: identity {product!r} is not an FM-1 package (FM-1_ and 3-8 digits)")
    if b"FELUCCA-LOADER-1" not in raw:
        sys.exit(f"{pkg}: no Felucca-family loader in it")
    lib = "\n".join(strip_module((WEB / f).read_text(encoding="utf-8")) for f in ("fm1pkg.js", "fm1ota.js"))
    meta = json.dumps({"version": version, "product": product, "sha256": hashlib.sha256(raw).hexdigest(),
                       "pkg": "data:application/octet-stream;base64," + base64.b64encode(raw).decode()})
    html = (WEB / "installer.html").read_text(encoding="utf-8")
    for mark in ("/*LIB*/", "/*META*/"):
        if html.count(mark) != 1:
            sys.exit(f"web/installer.html must contain {mark} once")
    Path(out).write_text(html.replace("/*LIB*/", lib).replace("/*META*/", meta), encoding="utf-8")
    print(f"{out}: KALK {version} ({product}, {len(raw)} B package)")


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(*sys.argv[1:4])
