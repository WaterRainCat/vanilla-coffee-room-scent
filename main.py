#!/usr/bin/env python3
"""Write a short luxury vanilla-coffee room scent recipe to the output file.

Stdlib only. Output path: $OUTPUT_PATH, else /output/entry.txt.
The recipe is validated on read-back against the 1-800 character gate.
"""

import os
import sys

RECIPE = """Velvet Espresso & Vanilla Simmer

2 tbsp coarse dark-roast grounds; 1 tbsp whole beans; 1.5 tsp vanilla
extract; 1 tsp dark brown sugar; 0.5 tsp cocoa; 1 cinnamon stick;
2 crushed cardamom pods; 2 strips dried orange peel; pinch sea salt;
750 ml water.

1. Dry-toast beans, cinnamon and cardamom in a pan, medium heat,
60 seconds.
2. Add all else except 0.75 tsp vanilla; bare-simmer, lowest heat,
10 minutes, never boiling.
3. Off the heat, stir in the last vanilla; leave uncovered in the
room. Refresh twice: hot water, 5 minutes' gentle heat. Then discard.

Room scent only, never on skin; never leave unattended.
Scent: espresso crema in vanilla custard, cocoa-cinnamon dust, an
orange-cardamom lift—deep coffee, bright vanilla, neither dominant.
"""


def main() -> int:
    text = RECIPE.strip() + "\n"
    out = os.environ.get("OUTPUT_PATH") or "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)

    with open(out, encoding="utf-8") as f:
        back = f.read()
    assert back == text, "read-back mismatch"
    assert back.strip(), "entry is only whitespace"
    assert 1 <= len(back) <= 800, f"entry is {len(back)} chars, gate is 1-800"
    print(f"wrote {len(back)} chars to {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
