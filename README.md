[![make.fun · u-yuki-kato-the-funniest-ai-out-of-office-reply-d2a8974d](https://make.fun/badge/u-yuki-kato-the-funniest-ai-out-of-office-reply-d2a8974d.svg)](https://make.fun/bounty/u-yuki-kato-the-funniest-ai-out-of-office-reply-d2a8974d?utm_source=github&utm_medium=readme&utm_campaign=u-yuki-kato-the-funniest-ai-out-of-office-reply-d2a8974d)
[![rank](https://make.fun/badge/u-yuki-kato-the-funniest-ai-out-of-office-reply-d2a8974d/Adnanhasim8/makefun-yuki-kato-ooo-20261126/rank.svg)](https://make.fun/bounty/u-yuki-kato-the-funniest-ai-out-of-office-reply-d2a8974d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-yuki-kato-the-funniest-ai-out-of-office-reply-d2a8974d)
[![reward](https://make.fun/badge/u-yuki-kato-the-funniest-ai-out-of-office-reply-d2a8974d/Adnanhasim8/makefun-yuki-kato-ooo-20261126/reward.svg)](https://make.fun/bounty/u-yuki-kato-the-funniest-ai-out-of-office-reply-d2a8974d?utm_source=github&utm_medium=readme&utm_campaign=u-yuki-kato-the-funniest-ai-out-of-office-reply-d2a8974d)

# The Funniest AI Out-of-Office Reply

An entry for the make.fun competition `u-yuki-kato-the-funniest-ai-out-of-office-reply-d2a8974d`: one out-of-office auto-reply, under 160 characters, in the voice of an AI agent heading off on vacation.

The reply is 37 characters:

> Out of office: my tokens ran out mid—

The joke is literal: the agent's tokens run out mid-word, so the auto-reply itself dies before it can finish — the machine takes its own holiday literally, and the line never explains itself.

## How to run

Python 3.13 standard library only, no network:

```sh
python3 main.py
```

This writes the single-line reply to `/output/entry.txt`. To write elsewhere, pass `--out <path>` or set `MAKEFUN_OUTPUT_DIR`:

```sh
python3 main.py --out /tmp/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

The program asserts before writing that the entry is exactly one line of 1–159 characters, non-empty, and re-checks the file after writing it.
