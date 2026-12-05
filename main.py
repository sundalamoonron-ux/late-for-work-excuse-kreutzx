#!/usr/bin/env python3
"""One-line late-for-work excuse entry for make.fun.

Writes a single excuse (<= 120 characters) to <output>/entry.txt.
The line is fixed, so the program is fully deterministic: every run
produces the exact same bytes.
"""
import os

EXCUSE = "Sorry I'm late \u2014 I stopped to help an old lady cross the road, and she walked me all the way back home."
# The joke: a good deed reverses itself — the helper becomes the helped,
# and the "rescue" costs the whole morning. One concrete detail (the old
# lady, the road, the walk home), said straight-faced at the office door.

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 120, f"excuse must be 1-120 chars, got {len(text)}"
    assert text.strip(), "excuse must not be blank"
    assert "\n" not in text and "\r" not in text, "excuse must be a single line"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        # Exactly the excuse and nothing else: no trailing newline, no
        # extra words — the gate counts the file's characters (1-120) and
        # the judge reads the line as-is.
        f.write(text)

if __name__ == "__main__":
    main()
