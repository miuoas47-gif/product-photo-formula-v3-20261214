#!/usr/bin/env python3
"""Emit a reusable one-slot product-photo prompt."""

import os
from pathlib import Path

ENTRY = """One-Slot Product Shot: change the noun, keep the storefront

REPLACE ONLY [PRODUCT], PASTE THE REST AS-IS:
"[PRODUCT] alone, centred hero shot, three-quarter view at eye level, 85mm lens, filling 75% of a vertical 4:5 frame; matte warm-white seamless backdrop, pale stone surface; soft diffused daylight upper-left, gentle fill right, one soft shadow beneath; premium catalogue style, photorealistic, tack-sharp, true colour, high resolution."
Stage, light, lens and finish stay fixed, so listings share one look.
LEAVE OUT: hands, people, text, logos, props, clutter, glare, warped edges, duplicates, cropped corners.
EXAMPLE: swap in "matte black insulated bottle" -- same sentence, its catalogue shot, nothing else changes.
TRICKY SURFACES, APPEND ONE: reflective -> "broad softbox reflection, no hard glints"; transparent -> "backlit, edges defined on a deeper backdrop"; fabric -> "natural drape, visible weave, no harsh folds".
"""


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "./out")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
