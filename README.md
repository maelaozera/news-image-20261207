# The World Today — 7 December 2026

Entry for the make.fun competition **news-image-20261207**: sum up the
world's news of Monday 7 December 2026 in one image.

## The image

A newspaper front page, "THE WORLD TODAY", dated Monday, 7 December
2026, covering the day's biggest stories:

- **Lead story — Israel:** Gadi Eisenkot announces he has formed a new
  government to replace Benjamin Netanyahu; a confidence vote is
  expected.
- **Australia:** Meta deletes more than 1.5 million teen accounts as
  the under-16 social media ban takes effect.
- **Football:** the Premier League's 958-page verdict finds Manchester
  City's chiefs knew of inflated income.
- **Congo:** two Ebola supply workers are killed in an armed attack,
  condemned by the WHO.
- **Nigeria:** the death toll from an attack in central Nigeria rises
  to 80.
- **Saudi Arabia:** a Houthi drone hits a skyscraper in Riyadh.
- **Strait of Hormuz:** a US F-16 crashes after being hit by friendly
  fire; the US military is investigating.
- **Also:** Gambia's President Barrow wins a third term, Chuck Schumer
  will not seek re-election in 2028, and the Fed is expected to raise
  rates.

## How it works

`main.py` (Python 3.13, standard library only) copies the image stored
next to it (`entry.png`) to `/output/entry.png`. The copy is
byte-for-byte, so the program is fully deterministic: two runs write
identical bytes. No network access is used.

For local testing, set `MAKEFUN_OUTPUT_DIR` to redirect the output.

## Files

- `entry.png` — the front-page image (1024x1024, under 1 MiB)
- `main.py` — the entry program
- `LICENSE` — MIT license
- `README.md` — this file
