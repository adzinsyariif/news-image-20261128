# The World on Saturday — 28 November 2026

[![make.fun bounty](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/adzinsyariif/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/adzinsyariif/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128)

Entry for the make.fun bounty **news-image-20261128** ("Sum up 28 November's
world news in one image"): one 1024×1024 broadsheet page summing up Saturday
28 November 2026.

## The image

`entry.png` is a newspaper front page for the day:

- **Masthead** naming the day — Saturday 28 November 2026.
- **Lead story**: the explosives-depot blast beside a school in Kunar,
  Afghanistan (10 killed, ~110 wounded), with a numbers box and a
  morning-to-evening day timeline.
- **At a glance** box plus a dotted world map with the day's datelines.
- **Six region blocks** — North America, Latin America, Europe, Middle East,
  Africa, Asia · Oceania — each with 3–4 short dated headlines.
- **Sport & Culture** strip and a **More Saturday** ticker for extra breadth.
- **Markets strip** with the close of 28 November 2026.

Every story on the page was first reported on Saturday 28 November 2026.
The full research log — each story, its facts, and its sources — is in
[`NOTES.md`](NOTES.md). Stories whose first reports fell on 26–27 November
(Canada Bill 21, Argentina central-bank law, German budget vote) were
checked and deliberately excluded.

## How it runs

- `render.py` draws `entry.png` with Pillow (build-time only; fonts from
  `/usr/share/fonts/truetype/noto/`).
- `main.py` is the submitted program: standard-library-only Python 3.13 that
  copies the bundled `entry.png` to `MAKEFUN_OUTPUT_DIR` (default `/output`)
  as `entry.png`. No network; both runs write identical bytes.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [`LICENSE`](LICENSE).
