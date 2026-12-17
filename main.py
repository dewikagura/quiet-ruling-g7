# SPDX-License-Identifier: MIT
"""Write the single group-chat reply to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "Ruling: whoever types next is volunteering to host Christmas, "
    "cook for everyone, and explain this thread to Mom in person."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280
    assert len(ENTRY.split()) <= 25
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        target = Path("output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
