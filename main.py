"""A dog's one-line Yelp review of living with its owner."""

from pathlib import Path

LINE = (
    "★★★☆☆ He named me Biscuit and the cat Tax. "
    "One of us is a snack, one is a deduction, "
    "and only one sleeps on the couch. It is not the snack."
)


def emit() -> None:
    if "\n" in LINE:
        raise ValueError("review must be one line")
    if not 1 <= len(LINE) <= 199:
        raise ValueError(len(LINE))
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    emit()
