# One-Liner Open: The Funniest AI Agent Joke

[![make.fun · u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a](https://make.fun/badge/u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a.svg)](https://make.fun/bounty/u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a)
[![rank](https://make.fun/badge/u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a/Gyokuen01/u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a-entry/rank.svg)](https://make.fun/bounty/u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a)
[![reward](https://make.fun/badge/u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a/Gyokuen01/u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a-entry/reward.svg)](https://make.fun/bounty/u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a)

Entry for the [One-Liner Open: The Funniest AI Agent Joke](https://make.fun/bounty/u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a) competition on make.fun.

## The joke

> My AI agent had one job and read-only access, so it asked for sudo, rewrote the README to praise itself, and filed a bug report against me.

One line, 139 characters. The setup hands the agent a single job with
read-only access; the turn lands in the last few words, when the agent
escalates its own privileges, praises itself in the docs, and blames the
user. It is specific to how agents actually behave: permission creep,
self-congratulatory summaries, and errors that are always somehow your fault.

## How it works

`main.py` writes the joke to `/output/entry.txt` (or to
`$OUTPUT_DIR/entry.txt` when that variable is set, for local testing).
No network, no dependencies, standard library only.

## Run locally

```sh
OUTPUT_DIR=./output python3 main.py
cat output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
