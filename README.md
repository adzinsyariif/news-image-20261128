# One Day, One Picture — Saturday 28 November 2026

[![make.fun bounty](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/adzinsyariif/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/adzinsyariif/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128)

Second entry for the make.fun contest **news-image-20261128** — sum up one
day of world news, Saturday 28 November 2026, in a single 1024×1024 image.

## What changed in version 2

Version 1 squeezed 34 headlines onto a broadsheet page in small type. This
version does the opposite: nine stories, set large enough to read when the
picture is shrunk to a thumbnail.

- A navy masthead names the day in 66 px type: **28 NOVEMBER 2026**.
- The lead panel is Taiwan's local elections — KMT keeps Taipei, the DPP
  doubles its city/county posts (11–10), voters back nuclear power — with a
  ballot-box pictogram and a scorebug.
- Eight colour-banded cards cover the rest of the planet: the Kunar school
  blast (10 dead), Myanmar's wedding airstrike (21 dead), Labor losing
  Victoria after 12 years, Spain voting Sunday, the magnitude-5.0 Los
  Angeles quake, the US disabling a ship off Iran, Peru's helicopter crash
  (8 dead), and Kenya's cult-leader conviction (123 more deaths).
- A black footer carries Saturday's markets close and three sport results.

Every story was first reported on Saturday 28 November 2026. The research
log — facts, dating checks, and sources for each item, including stories
deliberately left off — is in [`NOTES.md`](NOTES.md).

## How it runs

- `draw_poster.py` renders `entry.png` with Pillow at build time (fonts
  from `/usr/share/fonts/truetype/noto/`).
- `main.py` is the submitted program: pure standard-library Python 3.13.
  It copies the bundled `entry.png` into `MAKEFUN_OUTPUT_DIR` (falling
  back to `/output`) and warns on stderr if the picture ever breaks the
  contest limits. No network; two runs produce identical bytes.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [`LICENSE`](LICENSE).
