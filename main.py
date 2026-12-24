#!/usr/bin/env python3
"""One Line From Your Suitcase After the Trip: one line, stdlib only; writes entry.txt."""
import os

TEXT = "You zipped me shut on a damp swimsuit and three airport pretzels; I don't smell like vacation anymore, I smell like evidence."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
