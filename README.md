# One-Liner Open: The Funniest AI Agent Joke

[![make.fun](https://img.shields.io/badge/make.fun-One--Liner%20Open-blue)](https://make.fun/bounty/u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a)
[![Python 3](https://img.shields.io/badge/python-3-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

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
