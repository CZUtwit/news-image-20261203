# news-image-20261203

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/CZUtwit/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/CZUtwit/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

make.fun bounty entry: sum up Thursday 3 December 2026's world news in one image.

![entry](entry.png)

## What is in the image

- 48 stories that happened or were first reported on Thursday 3 December 2026
  (in some time zone), across 11 regions including space. Completed-day
  edition: Thursday outcomes replace every scheduled or pending item
  (Rajya Sabha 177-65, Clipper pass completed, Hasan execution moved to
  Saturday, Asia closing prices).
- 13 main stories in 13 distinct fields, each with a drawn scene strip, a
  keyword badge, a place/field header, a source line and a reporting-status
  badge (OFFICIAL / CONFIRMED / REPORTED / CLAIM).
- Story No.1 carries Wednesday's toll-by-city chart as confirmed Thursday,
  plus Thursday's new Obolon strike; a schematic world map pins all 13 main
  stories.
- 35 further dated stories in the ALSO list, each with its outlet named,
  set large enough to read at thumbnail size.
- A DATE CHECK box listing earlier stories left out (including Wednesday's
  NSA warning and Papua New Guinea's Wednesday Bougainville vote), later
  events still ahead, and the cases where the local hour decides the date.
- A numbers band and a UTC timeline of the completed day.

## Build

`tools/make_image.py` draws `entry.png` deterministically with Pillow
(1024x1024, well under the 1 MiB cap; two runs produce identical bytes).
`main.ts` copies `entry.png` to the output directory.

Bounty: https://make.fun/bounty/news-image-20261203
