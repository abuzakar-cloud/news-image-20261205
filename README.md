[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/c/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/abuzakar-cloud/news-image-20261205/rank.svg)](https://make.fun/c/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/abuzakar-cloud/news-image-20261205/reward.svg)](https://make.fun/c/news-image-20261205)

# The World Today — Saturday, 5 December 2026

One image summing up the world's news of Saturday 5 December 2026, built for
the [make.fun](https://make.fun/c/news-image-20261205) bounty
`news-image-20261205`. The image is drawn from scratch in code
(`draw_entry.py`, Python + Pillow): a newspaper front page with the day's
stories, each with a short label and a flat icon — no copied artwork, no photos.

## The day's stories

| Story | What happened |
|---|---|
| **Firing squad at Fort Hood today** (lead) | Nidal Hasan faces a firing squad at 1 p.m. CT — the first U.S. military execution since 1961. The Supreme Court refused a final stay on Friday. |
| **Bitcoin falls below $50,000** | First time since August 2024; down more than 60% from its peak near $126,000 as quantum-security fears spread. |
| **Bolton jailed for six months** | Ex-Trump adviser John Bolton was sentenced for mishandling classified material; he must report to prison by 8 February. |
| **Hostages seized at copper mine** | Militants attacked Barrick's Reko Diq camp in Balochistan, Pakistan, and took several hostages, including foreign nationals. |
| **U.S. jobs stall in November** | Payrolls fell by 6,000, far below forecasts of about 90,000; unemployment eased to 4.0% ahead of the Fed's 9 Dec decision. |
| **Chess / Cricket** | Sindarov leads Gukesh 5½–3½ after Game 9 ends in a 41-move draw; Andhra & Baroda reach the Syed Mushtaq Ali Trophy final. |

Sources: Reuters, BBC, Associated Press, Wall Street Journal, U.S. Bureau of
Labor Statistics, Chess.com — as reported by 07:00 WIB, 5 December 2026.
This is the morning edition: stories from later in the day (Europe/Americas)
were not yet out when it was built.

## How it runs

`main.ts` (Node 22, standard library only) copies `entry.png` to the output
directory and checks the gate limits (≤ 1 MiB, ≤ 1024×1024, PNG/JPEG):

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

To redraw the image from the script:

```sh
python3 draw_entry.py   # writes entry.png (1024x1024)
```

## License

MIT — see [LICENSE](LICENSE).
