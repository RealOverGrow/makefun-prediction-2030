"""The Funniest 2030 Prediction in One Line — make.fun entry.

Gate (from the bounty description, re-verified 2026-12-17): a program
that writes a single funny, realistic one-line prediction about the
world in 2030, at most 160 characters, wholesome for all ages.
Delivery: the line is WRITTEN to $OUTPUT_DIR/entry.txt (default
/output) — print alone is not delivery (Lesson 41).
"""

import os

LINE = (
    "By March 2030 my landlord's AI will raise rent $212 for "
    "'sunlight usage' and $48 for 'hallway ambience,' so I'll apply "
    "to sublet my closet to myself for $600."
)


def main() -> None:
    # Gate assert: one line, 1..160 characters, wholesome prediction.
    assert "\n" not in LINE and "\r" not in LINE, "must be one line"
    assert 1 <= len(LINE) <= 160, f"gate: {len(LINE)} chars, max 160"

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
