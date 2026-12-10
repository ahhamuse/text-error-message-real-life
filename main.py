"""Funniest Error Message for Real Life Wins — make.fun entry.

Writes one single-sentence error message for an everyday human problem,
with a realistic error code, to /output/entry.txt.
"""

import os

ENTRY = "Error 403 Forbidden: you do not have permission to remember why you walked into this room."


def main() -> None:
    # Self-check against the sealed gate: 1-180 chars, one sentence, <=25 words.
    assert 1 <= len(ENTRY) <= 180, "entry must be 1-180 characters"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be one sentence"
    assert len(ENTRY.split()) <= 25, "entry must be at most 25 words"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} chars, {len(ENTRY.split())} words)")


if __name__ == "__main__":
    main()
