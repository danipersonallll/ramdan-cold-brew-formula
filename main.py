#!/usr/bin/env python3
"""Cold brew concentrate formula - one recipe line, ratio first, secret last."""
import os
from pathlib import Path

RECIPE = (
    "80g coarse coffee (sea-salt grind) + 800g cold water; stir 10s, lid, "
    "steep 16h. Paper-filter, never squeeze. Dilute 1:1 over ice. "
    "Secret: bloom with 80g water for 1 min first."
)
MAX_CHARS = 180


def main() -> None:
    assert 0 < len(RECIPE) <= MAX_CHARS, len(RECIPE)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(RECIPE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
