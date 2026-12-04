[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/itserwe/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/itserwe/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

# The World Today — 4 December 2026

A one-page world newspaper for Friday 4 December 2026: 38 stories from
five regions, drawn as a single 1024×1024 front page.

## What's on the page

- **Lead stories:** Papua unrest kills 62 and displaces 11,111; Kyiv bombed
  for a third straight day, Oasis mall destroyed; González returns to
  Venezuela after 27 months in exile.
- **11 more picture stories:** Nvidia's Huang grilled over China chip
  smuggling, Saudi defence stops a Houthi missile over Riyadh, Kim returns
  from Beijing, Trump signs a permitting bill and 63 pardons, Abby Choi
  verdict in Hong Kong, Carney drops Canada's 2030 emissions target,
  Vučić's party boycotts Serbia's 27 December vote, the EU cuts asylum
  relocation to 30,000, Japan recognises overseas same-sex marriages, oil
  slumps as US supply hits a record, and a general strike paralyses Italy.
- **24 more briefs**, a "THE DAY IN UTC" timeline, a "BY THE NUMBERS" strip,
  a "WHERE IT HAPPENED" world map with 14 numbered pins, a quick digest,
  and a DATE CHECK box noting what was left out on purpose and what had not
  happened yet at build time (15:00 WIB).

## How it was made

The front page (`entry.png`) was drawn in code with Pillow in the build
session — serif masthead and headlines (Playfair Display), justified body
text with drop caps (Newsreader), hairline and double rules, off-white
paper (#f4efe6) with a light grain. No photographs, no AI-generated images:
every drawing is original procedural art.

## Running it

`main.py` uses only the Python standard library. It copies the pre-drawn
`entry.png` from this repo to `$MAKEFUN_OUTPUT_DIR` (default `/output`):

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

## Sources

BBC, Reuters, Guardian, Al Jazeera, Antara, SCMP, Japan Times, CNA.
All stories were first reported on Friday 4 December 2026.
Drawings: original, drawn in code.

## License

MIT — see [LICENSE](LICENSE).
