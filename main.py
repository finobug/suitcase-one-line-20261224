#!/usr/bin/env python3
"""One Line From Your Suitcase After the Trip."""

import os

LIMIT = 160
TEXT = "You zipped me shut on a damp swimsuit and three airport pretzels; I don't smell like vacation anymore, I smell like evidence."


def main() -> None:
    if len(TEXT) > LIMIT:
        raise ValueError(f"entry exceeds {LIMIT} characters: {len(TEXT)}")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
