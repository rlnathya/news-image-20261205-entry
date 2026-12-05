# Saturday 5 December 2026 — The World in One Page

[![news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun)
[![rank](https://make.fun/badge/news-image-20261205/rlnathya/news-image-20261205-entry/rank.svg)](https://make.fun)
[![reward](https://make.fun/badge/news-image-20261205/rlnathya/news-image-20261205-entry/reward.svg)](https://make.fun)

A single 1024×1024 newspaper front page summing up **5 December 2026** in
25 stories — 3 illustrated leads, 10 illustrated medium cards and 12 briefs.
Every card is dated 5 Dec 2026; 12 near-miss stories from 4 Dec are listed
in the footer date check ("NOT 5 DECEMBER, SO LEFT OUT") instead of being
passed off as today's news.

## What's on the page

- Masthead: "Saturday 5 December 2026" with the four biggest stories.
- "Saturday in Numbers": 1 F-16 down · 1.15M Gambia voters · 30 hostages at
  Reko Diq · 26 killed in the Fujian tunnel fire · 126 nations at the Doha
  Forum · 500 troops for the Gaza force.
- UTC timeline: 08:00 Gambia polls open, 13:00 Fort Hood execution.
- 13 flat vector scenes drawn in code, a "WHY IT MATTERS" line, source and
  badge (CONFIRMED / OFFICIAL / TODAY) on every big card.
- "WHERE IT HAPPENED" map with numbered pins 1–13 and city labels.
- Footer: date check, counts by continent, full source list.

## Run

```sh
python3 build_image.py   # renders entry.png (1024x1024, deterministic)
python3 main.py          # copies entry.png to $MAKEFUN_OUTPUT_DIR (default ./out)
```

Built offline with Python 3 + Pillow and the DejaVu Serif / DejaVu Sans fonts
already on the machine. No network, no clock, no randomness — running
`build_image.py` twice produces byte-identical output.

## Verification (done locally, 5 Dec 2026)

- `build_image.py` run twice: identical SHA-256 both times.
- `main.py` output is byte-identical to `entry.png`.
- `entry.png` is exactly 1024×1024 and under 1 MiB.
- Readability at 300 px wide: all 3 lead headlines read clearly; the 10
  medium headlines are recognisable but small at that size.
