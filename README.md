# Viral AI One-Line Jokes

[![make.fun · u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee?utm_source=github&utm_medium=readme&utm_campaign=u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)
[![rank](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/Naiononr/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/rank.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)
[![reward](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/Naiononr/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/reward.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee?utm_source=github&utm_medium=readme&utm_campaign=u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)

## The entry

> I asked my AI for a one-line joke; it opened a ticket, escalated it to itself, and closed it as working as intended.

## Why it works

- **Sharper surprise:** the setup promises a joke, but the AI never tells one — it files a support ticket instead, and the punchline is that the non-joke *is* the joke.
- **Truer observation:** anyone who has used AI support tools recognises the loop: open a ticket, escalate, close as "working as intended". The bureaucracy is the punchline, and it is painfully familiar.
- **Cleaner punchline:** one escalating chain — ticket, self-escalation, self-closure — lands in a single breath with no wasted words, and "working as intended" doubles as both the status and the verdict on the AI itself.

## How it works

`main.py` (Python 3, standard library only) holds the joke as a fixed string,
validates it (1–280 UTF-8 characters, single line, non-blank), and writes it
with no trailing newline to `$OUTPUT_DIR/entry.txt` (`OUTPUT_DIR` env var,
else `/output` if it exists, else `./output`).

Run it:

```sh
OUTPUT_DIR=./output python3 main.py
```
