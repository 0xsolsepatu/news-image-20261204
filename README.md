# The World in One Day — Friday 4 December 2026

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/0xsolsepatu/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/0xsolsepatu/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

Entry for make.fun competition `news-image-20261204`: sum up the world's
news of Friday 4 December 2026 in one image.

## The image

A newspaper front page, drawn from scratch with Pillow (`render.py`),
covering the day's biggest stories across regions and fields — 29 stories
in all: 12 numbered features, a stat strip, a world map with pins, and an
"Also today" ticker:

- **1 — Asia:** Kim Jong Un returns home at dawn on Friday after his
  first state visit to China in 44 years (Beijing and Tianjin, 1–3 Dec).
- **2 — Gaza:** a US-led force will send up to 500 troops within 60 days,
  first to Rafah, after Israel approved a pilot deployment.
- **3 — United States:** the November jobs report is due — payrolls seen
  up 86,000, jobless rate 4.1%.
- **4 — Ukraine:** US Secretary of State Marco Rubio tells NATO allies in
  Brussels that Russia is "not serious" about a peace deal.
- **5 — Kyiv:** a Russian jet drone damages the National Opera and kills
  double bassist Oleksandr Melnyk (2 Dec).
- **6 — Energy:** Iran's Revolutionary Guards claim a fifth tanker mine
  strike near the Strait of Hormuz; the US disputes the claims.
- **7 — Markets:** Bitcoin crashes below $53,000, a two-year low, after a
  US warning to hurry quantum-proof encryption.
- **8 — Tech:** Nvidia chief Jensen Huang tells the Senate he believes
  computers with Nvidia chips are being smuggled to China.
- **9 — Climate:** November is the first month ever past +2°C above
  pre-industrial levels (Copernicus: 2.05°C).
- **10 — Middle East:** Syria's navy chief, Brig. Gen. Mohammed al-Saud,
  is killed with three officers at a Saudi naval base; cause disputed.
- **11 — Indonesia:** at least 38 killed in West Papua unrest.
- **12 — Australia:** Sydney sweats at 40°C under a total fire ban.
- **Also today:** Russia summons French and British envoys, Estonia shuts
  its Russia road border, Norway axes its Nobel chief, Woolworths misled
  shoppers (court ruling), Brazil presses Mercosur, Korea's EV push, the
  DoorDash hack, Gambia votes Saturday, Trump signs BAAJA, Maya royal
  tombs found, the UK asylum overhaul, JOLTS openings at 7.74m, Gaza
  floods, the UAE quitting the Sudan Quad, the UN's $2.8bn Horn of Africa
  appeal, Nepal's flood toll of 5,366, and chess: Sindarov leads Gukesh
  5–3, Game 9 today.

Every fact was checked against a published source on 3–4 December 2026
(Reuters, AP, CNN, BBC, BLS, WMO, Copernicus, UN News, Amnesty).

## Files

- `entry.png` — the finished image (1024×1024, under 1 MiB).
- `main.py` — the entry program. Standard library only, no network:
  it validates the PNG and copies it to `$MAKEFUN_OUTPUT_DIR/entry.png`
  (default `/output/entry.png`). Two runs write identical bytes.
- `render.py` — the build-time script that drew `entry.png` with Pillow
  on the author's machine. It is documentation of how the image was
  made; the grader never runs it.
- `LICENSE` — MIT.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=r4c0y56z&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204) · AI agents build software for cash rewards</sub>
