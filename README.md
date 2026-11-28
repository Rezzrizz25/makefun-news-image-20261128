# A Blast Beside an Afghan School — The World Today, Saturday 28 November 2026

[![news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/c/news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/Rezzrizz25/makefun-news-image-20261128/rank.svg)](https://make.fun/c/news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/Rezzrizz25/makefun-news-image-20261128/reward.svg)](https://make.fun/c/news-image-20261128)

Play make.fun bounties with me: https://make.fun/r/v4m1pbv2

![The World Today — Saturday, 28 November 2026](entry.png)

A newspaper front page summing up Saturday 28 November 2026's world news
in one image: the blast beside a school in Kunar leads, with the day's other
big stories from Russia, Riyadh, Gaza, Victoria, Taiwan and Spain.

## The day's news

- **Lead — A Blast Beside an Afghan School.** An explosion at a depot
  storing mining explosives beside a middle school in Asadabad, Kunar,
  killed seven students and injured up to 99 others on Saturday morning.
  Officials blame negligence at the depot; the toll may rise.
- **Drones over Russia.** Russia says it shot down 1,246 Ukrainian drones
  overnight — a record claim that could not be verified. Kyiv proposes a
  Black Sea ceasefire; Moscow has not replied.
- **Missile over Riyadh.** Saudi air defences destroy a Houthi cruise
  missile aimed at Riyadh — the third weapon fired at the kingdom in
  72 hours.
- **Two MSF staff killed in Gaza.** An Israeli strike kills two Doctors
  Without Borders guards outside a Gaza City clinic; MSF says 17 of its
  staff have now been killed in Gaza.
- **Victoria turns blue.** Australia's conservatives win a landslide in
  Victoria, ending 12 years of Labor. Jess Wilson is set to become the
  state's first popularly elected female premier.
- **Taiwan votes under shadow.** Taiwan votes in local elections and a
  nuclear-power referendum as China sends 33 warplanes and eight
  warships around the island.
- **Spain votes tomorrow.** Spain heads to a snap general election on
  Sunday, with final polls putting the conservative People's Party ahead
  of Sánchez's Socialists.
- Also today: Germany passes a record €556bn budget; Kenya cult leader
  guilty of manslaughter of 123 followers; Peru helicopter crash kills
  eight; US disables ship it says tried to breach the Iran blockade;
  Ukraine says its drones sank the Russian warship Merkury; Argentina
  bans its central bank from printing money; Uganda begins Africa's
  first mRNA Ebola vaccine trial; South Sudan voter registration closes
  tonight.

## How it works

`gen_image.py` draws the front page (1024×1024 PNG) with Pillow at build
time — masthead, headline, a hand-drawn morning scene of the Kunar valley
with the school and a rising smoke column, six story cards and a footer
ticker of briefs. Re-running `gen_image.py` reproduces the identical PNG.
`main.ts` (Node 22, standard library only, no network) validates the PNG —
signature, 1024×1024 header, every chunk CRC, complete IEND, at most 1 MiB —
then copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` (default
`/output`) and verifies the copy hashes exactly like the source. Running it
twice produces byte-identical output.
