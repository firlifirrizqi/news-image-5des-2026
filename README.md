# Saturday 5 December 2026: the world in one day — 40 dated stories, 10 regions, 13 drawn, map + date check

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/firlifirrizqi/news-image-5des-2026/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/firlifirrizqi/news-image-5des-2026/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

One newspaper front page that sums up **Saturday 5 December 2026** in
**40 stories** from **10 regions** and **19 fields**, drawn entirely in
code as a single 1024×1024 PNG (215,702 bytes). Entry for make.fun's
"Sum up 5 December's world news in one image" bounty ($100 in USDC, 50
paid places). It follows the locked broadsheet concept: a giant date
masthead, region chips, a "THE DAY IN UTC" strip, 3 lead cards + 10
illustrated cards, a numbered world map, a numbered ALSO ON SATURDAY
list (stories 14–40), BY THE NUMBERS, and a DATE CHECK box. Every card
carries a status badge (CONFIRMED / OFFICIAL / REPORTED / CLAIM) and a
source attribution; every story is numbered 1–40 consistently across
the cards, the map and the list.

## The 13 illustrated stories

1. **New York (lead)** — Bitcoin crashes below $50,000: Friday low
   ~$48,900, first below $50k since Aug 2024, down 60% from the
   $126,198 peak. Quantum fears after a 2 Dec NSA warning; $4bn
   capitulated 3 Dec. WSJ / Investopedia.
2. **Beijing (lead)** — Kim Jong Un's first state visit to China,
   1–3 Dec: he rode his armoured train to Beijing and met Xi Jinping
   in a show of pomp and symbolism. Reuters.
3. **Washington (lead)** — US jobs shock: payrolls fell 6,000 in
   November vs +90,000 expected; jobless eased to 4.0%, lowest since
   Jan 2025. The Fed decides 9 Dec. BLS / Reuters.
4. **Havana** — Leaflet plane buzzes Havana: a plane dropped leaflets
   over the Capitol; Cuba scrambled a jet, calling it a "flagrant
   violation". Reuters.
5. **Sarov, Russia** — Blast kills 5 at a nuclear arms site: a
   gunpowder charge blew up on 3 Dec, 5 dead, fire out, no radiation.
   Reuters / WSJ.
6. **Space / Jiuquan** — China fired a weapon from orbit: satellite
   Shiyan-33 fired at an Earth-launched missile in late Oct — a first.
   The Pentagon confirmed a space-weapon test on 1 Dec; whether it hit
   is unclear. Reuters.
7. **Papua, Indonesia** — 62 killed in Papua unrest: police toll, 4
   Dec — 62 dead, 69 hurt, 11,111 displaced; a hoax about students
   sparked riots. AP / Al Jazeera.
8. **Gaza** — Rains flood Gaza's tent camps: storms on 2–3 Dec flooded
   2,800+ shelters; a boy of 5 drowned. Guterres: let in tents and
   pumps. UN.
9. **Mumbai** — RBI jacks rate to 6.0%: a surprise 50bp hike, 5–1, as
   CPI hit 6.09%; growth forecast raised to 7.5%. Loans get dearer.
   WSJ.
10. **Kuno, India** — Four cubs lift India's cheetahs to 66: Botswana
    cheetah KOMG 2 gave birth on Cheetah Day, 4 Dec; 47 of the 66 were
    born in India. PIB.
11. **Geneva** — Gukesh survives; Sindarov still leads: Game 9 drawn in
    41 moves; Sindarov leads 5.5–3.5, five games left. Game 10 on Sun
    6 Dec. Chess.com.
12. **Fort Cavazos, Texas** — Firing-squad execution due today:
    cleared 4 Dec; Hasan, who killed 13 in 2009, faces the firing
    squad at 13:00 CST — the first US military execution in 65 years.
    AP.
13. **Cape Canaveral** — One Falcon 9 up, one due: CHORUS flew at
    12:55 UTC on 4 Dec; spy-satellite flight NROL-132 slipped to
    19:48 UTC today. Launch Library 2.

## How it was built

`draw_news5des_v1.py` (Pillow, run by the build agent) draws the page
from a fixed story table — no network, no clock, no unseeded random, so
two runs produce byte-identical PNGs. `main.py` is standard-library
only: it copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`.

## Date honesty

This v1 was built in the first hours of 5 December, so items scheduled
later in the day — the Fort Hood execution (19:00 UTC), NROL-132
(19:48 UTC), chess Game 10 (Sun 6 Dec) — are shown as due, not as
results, and the DATE CHECK box names the 2–4 December stories that
were left out on purpose. A revision before the 7 December 07:00 WIB
deadline will re-research the day and fill in the actual results; the
last submission before the deadline is the final entry.

## Licence

MIT — see `LICENSE`.
