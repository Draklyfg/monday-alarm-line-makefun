"""Monday alarm excuse, final wording.

The alarm does the quitting; the narrator just reports the damage.
"""

import os
from pathlib import Path


# Final wording: exact time up front, last word carries the punchline.
EXCUSE_LINE = (
    "Sorry I'm late — my 6:30 alarm rang for four seconds, whispered "
    "'you've got this,' then retired to a beach I can't afford."
)


def write_excuse() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE_LINE, encoding="utf-8")


if __name__ == "__main__":
    write_excuse()
