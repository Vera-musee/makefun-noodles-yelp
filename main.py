"""Your Instant Noodles' One-Line Yelp Review of Your Life Choices.

Writes the review to <output_dir>/entry.txt. Standard library only,
no network, no randomness, fully deterministic.
"""

import os
from pathlib import Path

LINE = (
    "1 star: ate me at 2am over the sink, no egg, no shame — "
    "sir, I'm not dinner, I'm a cry for help with seasoning."
)


def main() -> None:
    stripped = LINE.strip()
    if not stripped or len(stripped) > 140 or "\n" in stripped:
        raise ValueError("line must be one line of 1-140 characters")
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
