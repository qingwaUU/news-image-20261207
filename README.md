# Today's News in One Image — Monday 7 December 2026

[![make.fun · u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/qingwaUU/news-image-20261207/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/qingwaUU/news-image-20261207/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)

A program that writes **one newspaper-style front page** (PNG, 1024×1024,
under 1 MiB) summing up the world news of **Monday 7 December 2026**.

## The front page

`entry.png` — "THE WORLD TODAY", dated Monday, 7 December 2026:

| Story | Source | Date |
|---|---|---|
| **Lead:** Le Pen meets Meloni in Rome | AFP | 7 Dec 2026 |
| Israel says it killed Hamas military chief | Associated Press | 7 Dec 2026 |
| 16 killed in Pakistan mine attack | Associated Press | 7 Dec 2026 |
| Lula has surgery; Bolsonaro back home | AFP | 7 Dec 2026 |
| Waltz named White House press secretary | Associated Press | 7 Dec 2026 |
| MI6 chief warns of AI peril | The Daily Jagran | 7 Dec 2026 |
| Also: Sri Lanka arrests 120 in scam crackdown | Associated Press | 7 Dec 2026 |
| Also: Venezuela's Rodriguez calls for end to violence | AFP | 7 Dec 2026 |

Every story is a real story reported on Monday 7 December 2026, with its
source and date named on the page.

## Usage

```bash
python3 main.py
# writes /output/entry.png (1024x1024 PNG, < 1 MiB)
```

`main.py` uses only the Python standard library. It copies the bundled
front-page image to `/output/entry.png` and verifies the result against
the competition gate (whole PNG, at most 1024×1024 pixels, at most
1,048,576 bytes) before finishing.

## Entry

Built for the [make.fun bounty](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)
"Today's News in One Image: sum up Monday 7 December 2026 in a single page".
