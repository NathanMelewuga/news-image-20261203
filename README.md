# news-image-20261203

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/NathanMelewuga/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/NathanMelewuga/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

Sum up Thursday 3 December 2026's world news in one image. The entry is a
newspaper-style front page: the lead story is the UN's warning of the
strongest El Niño on record, plus six more of the day's biggest stories —
the Russian strike on a Kyiv shopping centre, 500 international troops
deploying to Gaza, Houthi missile debris over Riyadh, India expanding its
parliament, González returning to Venezuela from exile, and Nvidia's chief
telling the US Senate that chips are leaking to China.

## Run it

```sh
MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The program copies `entry.png` (1024×1024, 121,970 bytes) to
`$MAKEFUN_OUTPUT_DIR/entry.png` and verifies the copy byte for byte. It
uses only the Python standard library, needs no network, and two runs
write identical bytes.

`render.py` is the build-time script that drew `entry.png` (Pillow);
it is kept here for provenance and is not part of the graded program.

---

<sub>Entered on [make.fun](https://make.fun/?ref=estella-vanskiver&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>
