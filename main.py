#!/usr/bin/env python3
"""Write the Kitchen Candle entry text to /output/entry.txt."""

import os

ENTRY = """Mahogany Teakwood, Kitchen Version (original inspired-by blend, public notes only)
One 240 ml jar, ~200 g poured: warm mahogany and black teakwood first, dry dark oak beneath, a cool frosted-lavender edge on top.

185 g soy container wax
15 g fragrance (~8% load): 6 g mahogany, 5 g black teakwood, 2.5 g dark oak, 1.5 g lavender candle-safe fragrance oils
1 ECO-10 cotton wick (~70 mm jar); thermometer, scale, heatproof jug

1. Fix wick dead-centre; hold upright with a peg.
2. Melt wax in jug over simmering water to 75°C, never direct heat.
3. Off heat at 65°C, stir fragrance in slowly 2 minutes to bind it.
4. Pour slowly at ~57°C; keep a spoonful back to fill any dip.
5. Cool undisturbed 24 h, cap, cure 10-14 days before lighting; soy throws best after the wait.
6. Trim wick to 5 mm; first burn until melt pool reaches glass (~2 h) to prevent tunnelling.

Safety: burn on a heatproof surface away from drafts/flammables, never unattended or over 4 h; stop with 1 cm wax left.
"""


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
