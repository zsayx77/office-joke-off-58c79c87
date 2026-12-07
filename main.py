#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off.

Writes one original office-life joke, a single sentence under 200
characters, to /output/entry.txt. Standard library only; no network.

The joke is checked against the competition gate before it is written:
UTF-8 text of 1 to 199 characters, a single sentence, not only
whitespace. If the check ever fails, the program exits non-zero and
writes nothing, so a broken entry can never be submitted.
"""
import os
import sys

JOKE = "I asked my boss for a raise and got a standing desk, so now I stand here underpaid."


def gate_ok(text: str) -> bool:
    """True when text passes the competition gate: 1-199 chars, one sentence."""
    if not text or text != text.strip():
        return False
    if not 1 <= len(text) <= 199:
        return False
    # Exactly one sentence: a single sentence-ending period, at the end.
    if text.count(".") != 1 or not text.endswith("."):
        return False
    return True


def main() -> None:
    if not gate_ok(JOKE):
        print("gate check failed: joke is not one sentence of 1-199 chars", file=sys.stderr)
        sys.exit(1)
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(f"wrote {len(JOKE)} chars to {path}")


if __name__ == "__main__":
    main()
