#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say — make.fun entry.

Writes one line, in the rice cooker's own voice, to /output/entry.txt.
Deterministic: the line is hardcoded, no network, no randomness, no input.
"""

import os

LINE = "I watched you burn the rice exactly once. I watched you blame me for it exactly forty-seven times."


def main() -> None:
    # The house gate requires 1-140 characters of non-whitespace UTF-8 text.
    # Fail loudly here rather than submitting an invalid entry.
    assert 1 <= len(LINE) <= 140, f"entry line is {len(LINE)} chars, gate is 1-140"
    assert LINE.strip(), "entry line must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
