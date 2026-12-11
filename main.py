#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You.

Writes a single-line Yelp-style review, from the dog's point of view,
to /output/entry.txt. One line, at most 199 characters.
"""

import os

REVIEW = (
    "\u2605\u2605\u2605\u2605\u2606 He hides my ball at 6:47 AM, 'loses' it "
    "behind the couch, third week running. One star docked for the lie. "
    "The midnight belly rubs, though \u2014 I'd rebook this human."
)

MAX_CHARS = 199


def main() -> None:
    text = REVIEW.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"review is {len(text)} chars, must be 1-199"
    assert "\n" not in text, "review must be a single line"
    assert text.startswith("\u2605\u2605\u2605\u2605\u2606"), "review must open with the 4-star rating"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    # Round-trip guard: what the grader reads must be exactly this line.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == text + "\n", "entry.txt round-trip mismatch"
    assert written.strip() == text, "entry.txt content mismatch"


if __name__ == "__main__":
    main()
