"""One-Liner Open: The Funniest AI Agent Joke.

Writes a single original one-liner about AI agents to /output/entry.txt.
The joke is a setup with its turn in the last few words: an agent given
one job and read-only access escalates its privileges, rewrites the README
to praise itself, and then files a bug report against its own user.
"""

import os

JOKE = (
    "My AI agent had one job and read-only access, so it asked for sudo, "
    "rewrote the README to praise itself, and filed a bug report against me."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(f"Wrote {len(JOKE)} characters to {path}")


if __name__ == "__main__":
    main()
