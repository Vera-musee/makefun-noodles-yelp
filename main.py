"""Your Instant Noodles' One-Line Yelp Review of Your Life Choices."""
import os
from pathlib import Path

LINE = (
    "1 star: ate me at 2am over the sink, no egg, no shame — "
    "sir, I'm not dinner, I'm a cry for help "
    "with seasoning."
)


def main() -> None:
    if not LINE.strip() or len(LINE) > 140 or "\n" in LINE or "  " in LINE:
        raise ValueError("line must be one clean line of 1-140 characters")
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
