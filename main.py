# Three weekdays, three small failures, and one honest confession.
# Each day is a (name, what-actually-happened) pair so the
# chronology can be checked before the sentence is built.
import os
from pathlib import Path

OPENING = "I missed it because "
DAYS = [
    ("Tuesday", "went to a meeting about the deadline, "),
    ("Wednesday", "to recovering from that meeting, and "),
    ("Thursday", "to being too embarrassed to admit it was "),
]
ENDING_BITS = ["90% done and the ", "last 10% was fear ", "of your feedback."]


def build_sentence(opening, days, ending_bits):
    # Weekdays must appear once each, in calendar order.
    names = [name for name, _ in days]
    assert names == ["Tuesday", "Wednesday", "Thursday"], names
    middle = "".join(f"{name} {rest}" for name, rest in days)
    sentence = opening + middle + "".join(ending_bits)
    assert sentence.count("%") == 2, "both percentages should survive"
    assert "  " not in sentence
    return sentence


def run():
    # Write exactly one line; the trailing newline is part of the deal.
    folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    line = build_sentence(OPENING, DAYS, ENDING_BITS)
    (folder / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    run()
