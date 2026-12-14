"""The honest excuse for missing a deadline, honest, slightly too honest."""

import os
from pathlib import Path

ENTRY = (
    "I missed it because Tuesday went to a meeting about the deadline, "
    "Wednesday to recovering from that meeting, and Thursday to being "
    "too embarrassed to admit it was 90% done and the last 10% was fear "
    "of your feedback."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
