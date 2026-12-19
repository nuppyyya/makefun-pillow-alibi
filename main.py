"""Entry for make.fun bounty: The Pillow's Alibi: One Funny Line.

Writes the pillow's one-line alibi to /output/entry.txt.
"""

import os
from pathlib import Path

TEXT = (
    "He set three alarms; I smothered every one. "
    "A pillow has one job, and I refuse to be unemployed."
)


def main() -> None:
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
