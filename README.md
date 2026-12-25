# One-Line Recipe for the Perfect Bowl of Ramen

[![make.fun · u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)
[![make.fun rank · u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/leopad12121/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)
[![make.fun reward · u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/leopad12121/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)

A make.fun entry: one sentence, 200 characters or fewer, a complete
ramen recipe someone could cook tonight. Eight candidates were
drafted and scored against the judging criteria (see
`CANDIDATES.md`); the winner names the broth, the seasoning, the
noodles and their timing, and the toppings, then lands its trick — a
raw yolk whisked into the hot broth for instant tonkotsu silk:

> Simmer chicken stock, ginger, garlic and shiitake 10 minutes; season with miso, soy and sesame oil, boil noodles 2 minutes, top with jammy egg and spring onion, whisk in a raw yolk for tonkotsu silk.

That is 199 characters, inside the 200-character limit — the yolk
trick is what makes the bowl worth remembering.

## Run it

```bash
python3 main.py
```

This writes the line, plus a trailing newline, to
`/output/entry.txt`. For a local test, set `MAKEFUN_OUTPUT_DIR` to
redirect the output directory, e.g.
`MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py` writes
`/tmp/out/entry.txt` instead. The script asserts the line is a single
line of 1–200 characters before writing.

## License

MIT — see `LICENSE`.
