# World News in One Image — 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/daiyang11/makefun-news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/daiyang11/makefun-news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

Entry for make.fun bounty: **Sum up 3 December's world news in one image**
($100, 50 places, deadline 5 Dec 2026 08:00)

## What it does

`generate.py` draws a 1024×1024 PNG summarising six real world-news
stories from 3 December 2026 (plus a sport line) and writes it to
`output/entry.png` (113 KiB, under the 1 MiB limit). No AI-generated
images. No network access is needed at generation time — all stories are
embedded in `generate.py` and verified against the original reporting.

`main.py` is the graded entrypoint: standard library only, it copies the
pre-generated `output/entry.png` to `/output/entry.png`, so both runs write
identical bytes.

## Run

```bash
pip install -r requirements.txt
python3 generate.py
# -> output/entry.png
python3 main.py
# -> /output/entry.png
```

## Stories (all 3 Dec 2026)

1. **Kim Jong Un in Beijing for first state visit in 15 years** — Reuters, 3 Dec 2026
   https://www.devdiscourse.com/article/international/4015574-reuters-world-news-summary
   (also: https://www.manilatimes.net/world)
2. **Germany plans a €6.7bn space defence package** — Reuters, 3 Dec 2026
   https://www.devdiscourse.com/article/international/4015574-reuters-world-news-summary
3. **Trump clears Syria to receive US military assistance** — Reuters, 3 Dec 2026
   https://www.devdiscourse.com/article/international/4015574-reuters-world-news-summary
4. **Ukraine appeals for air defences; Russian drone kills opera musician** — Reuters, 3 Dec 2026
   https://www.devdiscourse.com/article/international/4015574-reuters-world-news-summary
5. **India's Lok Sabha passes Delimitation Bill, parliament to grow to 850 seats** — Times Now, 3 Dec 2026
   https://www.timesnownews.com/education/school-assembly-news-headlines-today-dec-3-top-national-international-sports-updates-thought-of-the-day-article-156602692/amp
6. **US Senate unanimously passes Epstein files bill, sending it to Trump** — Associated Press, 3 Dec 2026
   https://www.wvlt.tv/2026/12/02/senate-passes-bill-allowing-states-victims-sue-epstein-files-sends-it-trump/

   Note: the Senate vote took place on Wednesday 2 Dec in Washington; the
   bill led 3 Dec headlines worldwide, which is why it is included.

Sport line: **Australia beat England by 33 runs in the T20 as Mitchell Marsh hit 105** — Times Now, 3 Dec 2026
https://www.timesnownews.com/education/school-assembly-news-headlines-today-dec-3-top-national-international-sports-updates-thought-of-the-day-article-156602692/amp

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>
