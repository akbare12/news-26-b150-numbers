# THE WORLD IN ONE PAGE — Thursday 26 November 2026

[![news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b150-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b150-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126)

One image summing up **Thursday 26 November 2026** in world news: **50 stories
across 10 regions** — 3 hero stories, 10 cards, 37 more in ALSO TODAY — plus a
world map with 10 numbered pins, a timeline strip, and a DATE CHECK that names
the big stories from other days that were deliberately left out.

## The three heroes

1. **Macy's 100th Thanksgiving Parade postponed** — delayed for the first time
   ever by weather; gusts of 60 mph, rescheduled to Saturday 28 Nov, 08:30 ET.
2. **IRGC claims 2 tankers hit by mines in the Strait of Hormuz** — one a
   supertanker carrying over 2 million barrels; the claim is unverified
   (tagged `[CL]`), UKMTO confirms a separate blast off Dubai; Brent $93.8.
3. **Trump tariffs: markets rebound** — 14 partners, China at 20%; STOXX 600
   +1.6%, MSCI +0.4%; Nvidia −3.91% to $149.30; gold $3,572.

Every card and ALSO item carries a literal tag: `[C]` confirmed, `[R]`
reported, `[CL]` claim. Bogor's flooded gold mine (13 dead, 13 missing) is
card 3. The map's pins are numbered 1–10 to match the cards, and Java is
drawn as a clearly visible island for the Bogor pin. A timeline strip under
the heroes marks the day's key moments, from the 10:00 NYC wind warning to
the Bogor toll.

## Layout (V146 — banded broadsheet)

Masthead, then a full-width hero band, two heroes side by side, a timeline
strip, 10 cards in two rows of five, and a bottom band with the world map on
the left and ALSO TODAY in three columns on the right. DATE CHECK and sources
in the footer.

## How to run

```sh
python3 gen.py      # renders entry.png (1024x1024, Pillow)
python3 main.py     # stdlib-only: copies entry.png to $MAKEFUN_OUTPUT_DIR
```

`gen.py` self-checks its geometry before saving: full text without clipping,
zero art/text and panel/panel overlap, every map pin on drawn land, and all
37 ALSO items present with tags.

Sources: Reuters, AP, BBC, CNN, UKMTO, ONS, FCC, KCNA.
