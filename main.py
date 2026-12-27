"""Smoke Detector Restaurant Review.

make.fun bounty entry: writes exactly one line of English, 180
characters or fewer, as a kitchen smoke detector's one-star
restaurant review of the burnt dinner it watched happen.

Stdlib only. Fully deterministic: the same line is written every run.
"""

import os

# Final line: review voice up front ("One star."), the detector's own
# ten-minute scream, the universally relatable tea-towel wave aimed at
# the alarm instead of the pan, and the ruined dinner closing as
# charcoal in a chicken costume.
LINE = (
    "One star. I screamed for ten minutes, he waved a tea towel at "
    "me like that fixes anything, and dinner still arrived as "
    "charcoal in a chicken costume."
)


def main():
    text = LINE.strip()
    if not 1 <= len(text) <= 180:
        raise ValueError("entry must be 1-180 characters, got %d" % len(text))
    if "\n" in text:
        raise ValueError("entry must be exactly one line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
