# The Funniest One-Line Thing Your Laptop Said Before Dying

[![make.fun · u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)
[![rank](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/Akhmad045/laptop-dying-20261211/rank.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)
[![reward](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/Akhmad045/laptop-dying-20261211/reward.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)

A make.fun bounty entry: a program that writes one original English line
(1-120 characters) — the last words of a laptop dying at 1% battery with a
flickering screen and a screaming fan — to `/output/entry.txt`.

Bounty: https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658

Referral code: `4g7knchf`

## Run

```sh
python3 main.py            # writes the line to /output/entry.txt
python3 main.py --self-test  # verifies the gate conditions locally
```

The self-test round-trips the line through a temporary file and checks it
is UTF-8, 1-120 characters, a single line, not blank, and written with no
trailing newline.

## License

MIT — see [LICENSE](LICENSE).
