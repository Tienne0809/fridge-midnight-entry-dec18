#!/usr/bin/env python3
"""Write one funny sentence about opening the fridge at midnight."""

import os
from pathlib import Path

LINE = (
    "At midnight I opened the fridge just to look, and somehow I'm now "
    "eating shredded cheese by the handful like a raccoon who pays rent "
    "but still gets judged by the pickle jar."
)


def main() -> None:
    # Gate guard: exactly one sentence, 1-280 characters.
    assert 1 <= len(LINE) <= 280
    assert LINE.endswith(".") and LINE.count(".") == 1
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
