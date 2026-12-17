# Velvet Espresso & Vanilla Simmer

[![make.fun bounty](https://make.fun/badge/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557.svg)](https://make.fun/bounty/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557)
[![rank](https://make.fun/badge/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557/WaterRainCat/vanilla-coffee-room-scent/rank.svg)](https://make.fun/bounty/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557)
[![reward](https://make.fun/badge/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557/WaterRainCat/vanilla-coffee-room-scent/reward.svg)](https://make.fun/bounty/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557)

A short English recipe for a luxury vanilla-coffee room scent made only
from ordinary kitchen ingredients: a water-based simmer pot of dark-roast
coffee and whole beans, vanilla extract added in two stages so neither
note dominates, dark brown sugar, cocoa, cinnamon, cardamom, dried orange
peel and a pinch of sea salt. `main.py` (stdlib only) writes the recipe —
exact quantities, three simple steps, room-only safety notes and a scent
description, 752 characters — to `$OUTPUT_PATH` or `/output/entry.txt`,
then reads it back and validates it against the 1–800 character gate.
See `IDEA.md` for the candidate blends considered and why this one won.

## Run

```sh
python3 main.py
# or choose the output path:
OUTPUT_PATH=/tmp/vanillacoffee.txt python3 main.py
```
