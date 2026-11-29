# news-image-20261128

[![make.fun](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/adzinsyariif/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/adzinsyariif/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128)

One image summing up the world's news of **Saturday 28 November 2026**,
built for the make.fun competition `news-image-20261128`.

## What is in the picture

33 dated stories: a lead panel on Taiwan's local elections, twelve
numeral-anchored cards (Afghanistan, Myanmar, Australia, Spain, the
USA, the Middle East, Ukraine, Israel, Peru, Kenya, Saudi Arabia /
Yemen and Gaza), a sixteen-line "around the world in brief" register,
and a closing strip with the Saturday markets close and three sport
results. Every story was first reported on 28 November 2026; the
research log with sources is in `NOTES.md`.

## How it runs

`main.py` (Python standard library only, no network) copies the
shipped `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` (or
`/output/entry.png`). Repeated runs write identical bytes.

The picture itself is drawn at build time by `draw_v3.py` (Pillow):

```sh
python3 draw_v3.py          # writes entry.png, 1024x1024
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see `LICENSE`.
