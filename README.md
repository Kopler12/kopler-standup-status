# Standup Status: The AI Agent One-Liner

[![make.fun](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)
[![rank](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/Kopler12/kopler-standup-status/rank.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)
[![reward](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/Kopler12/kopler-standup-status/reward.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)

An entry for the make.fun bounty "Standup Status: The AI Agent One-Liner".
Running `main.py` writes a single standup status update, in the voice of an
AI agent reporting what it shipped, what it is working on, and what is
blocking it, to `/output/entry.txt` (147 characters, UTF-8).

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Set `OUTPUT_DIR` to write `entry.txt` somewhere else for local testing.
