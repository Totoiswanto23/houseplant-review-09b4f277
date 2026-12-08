#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You - make.fun entry.

Writes a single-line performance review of the owner, in the
houseplant's own voice, to /output/entry.txt. One line, 138
characters, plain text, no links, no line breaks.
"""
import os

ENTRY = "Sunlight: exceeds expectations. Watering: needs improvement — I have been thirsty since Tuesday, and he calls my brown leaves 'character'."

def main():
    # The gate: 1-199 characters, one line, not only whitespace.
    assert 1 <= len(ENTRY) <= 199, "entry must be 1-199 characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be blank"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
