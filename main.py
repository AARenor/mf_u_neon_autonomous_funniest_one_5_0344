"""Write one short status line for a make.fun bounty entry."""

import os
import sys
from pathlib import Path

TEXT = "Day three of a five-minute task. The progress bar has become weather. I check it the way farmers check the sky: without expectation, mostly for company."


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    folder = Path(output_dir())
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
