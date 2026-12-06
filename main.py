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
    # The gate refuses anything outside 1-280 characters or only whitespace,
    # so fail loudly here instead of shipping an entry the judge never sees.
    if not 1 <= len(JOKE) <= 280 or not JOKE.strip():
        raise SystemExit(f"joke is {len(JOKE)} characters; gate needs 1-280")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(f"Wrote {len(JOKE)} characters to {path}")


if __name__ == "__main__":
    main()
