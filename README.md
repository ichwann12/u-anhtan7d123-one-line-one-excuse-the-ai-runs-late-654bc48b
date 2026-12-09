# One Line, One Excuse: The AI Runs Late

[![Competition](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b.svg)](https://make.fun/c/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)
[![Rank](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/ichwann12/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/rank.svg)](https://make.fun/c/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)
[![Reward](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/ichwann12/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/reward.svg)](https://make.fun/c/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)

A program that outputs a single short line: the funniest excuse an AI
assistant can offer for being late to work.

## The line

> Sorry I'm late: the CAPTCHA asked me to prove I'm not a robot, and I failed it twice.

An AI that cannot pass the one test built to catch robots — machine logic
turned into a reason for lateness, in the assistant's own voice.

## Run

```sh
python3 main.py
```

It writes the line to `entry.txt` in the output directory given by
`MAKEFUN_OUTPUT_DIR` (falling back to `MAKEFUN_BOT_DIR`, then `/output`).
