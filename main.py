#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You - make.fun entry.

Writes a single-line performance review of the owner, in the
houseplant's own voice, to /output/entry.txt. One line, 138
characters, plain text, no links, no line breaks.
"""
import os

ENTRY = "Sunlight: exceeds expectations. Watering: needs improvement — I have been thirsty since Tuesday, and he calls my brown leaves 'character'."

def validate(entry):
    """Check the entry against the bounty gates; raise ValueError on failure.

    Asserts are skipped under `python -O`, so the gates are enforced
    explicitly here instead.
    """
    if not 1 <= len(entry) <= 199:
        raise ValueError(f"entry must be 1-199 characters, got {len(entry)}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not entry.strip():
        raise ValueError("entry must not be blank")

def main():
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
