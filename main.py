#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off.

Writes one original office-life joke, a single sentence under 200
characters, to /output/entry.txt. Standard library only; no network.
"""
import os

JOKE = "I asked my boss for a raise and got a standing desk, so now I stand here underpaid."


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(f"wrote {len(JOKE)} chars to {path}")


if __name__ == "__main__":
    main()
