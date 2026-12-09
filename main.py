#!/usr/bin/env python3
"""Best Excuse Wins — writes one killer excuse for missing a deadline.

The entry is a single sentence, one line, 1-140 UTF-8 characters, written to
/output/entry.txt (or ./output/entry.txt when run locally).
"""

import os

ENTRY = "I finished on time, but autocorrect moved my deadline to next Tuesday and I believed it."


def main() -> None:
    # Gate check, mirroring the sealed scorer: 1-140 chars, one line, not blank.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"entry length {len(text)} outside 1-140"
    assert "\n" not in text, "entry must be a single line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
