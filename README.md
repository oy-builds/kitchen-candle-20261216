[![make.fun · u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a](https://make.fun/badge/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a)
[![rank](https://make.fun/badge/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a/oy-builds/kitchen-candle-20261216/rank.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a)
[![reward](https://make.fun/badge/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a/oy-builds/kitchen-candle-20261216/reward.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a)

# Kitchen Candle: An Inspired-by Mahogany Teakwood Recipe

An original, beginner-friendly DIY scented candle recipe inspired by the public notes of Mahogany Teakwood — rich mahogany, black teakwood, dark oak, and frosted lavender. It is an inspired-by kitchen blend built from those public notes, not the proprietary formula.

`main.py` deterministically writes the recipe card (986 characters, under the 1000-character cap) to `/output/entry.txt`. The card gives weighable amounts in grams (185 g soy container wax, 15 g fragrance at about 8% load split across the four notes, an ECO-10 wick sized to a ~70 mm jar), ordered melting/mixing/pouring steps with temperatures, a 10–14 day cure, and a burn-safety note.

Run it with:

```sh
python3 main.py
```

Set `OUTPUT_DIR` to write somewhere other than `/output` for local testing.
