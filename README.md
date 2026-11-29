# THE SATURDAY GAZETTE — 40 stories from Saturday 28 November 2026

[![competition](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/Valkyra54/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/Valkyra54/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128)

A one-page broadsheet front page summing up Saturday 28 November 2026 in a
single image: Russia's record drone swarm on Moscow, Gulf War DAY 274 with
the Strait of Hormuz shut, Spain voting tomorrow, Russell on pole in Qatar,
and 36 more stories from five continents — with a numbered world map, a
market strip (Friday's close) and an ALSO brief list.

## How it is built

- `render.py` (Pillow, build time only) draws the 1024×1024 broadsheet from
  the researched stories and saves `entry.png`. It asserts all 40 stories
  are covered exactly once.
- `main.py` (standard library only) validates `entry.png` — PNG signature,
  IHDR dimensions at most 1024×1024, size at most 1 MiB, IEND tail — and
  copies it to `$MAKEFUN_OUTPUT_DIR`.

## License

MIT — see [LICENSE](LICENSE).
