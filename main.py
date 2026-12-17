"""Emit a single excuse for arriving late at the office."""

import pathlib
import os

EXCUSE = (
    "Sorry I'm late — I set five alarms, they formed a union, "
    "and this morning they voted to strike."
)


def deliver() -> None:
    # The gate allows one line of 1-140 characters, never blank.
    if not 1 <= len(EXCUSE) <= 140 or "\n" in EXCUSE or not EXCUSE.strip():
        raise ValueError("excuse must be a single non-blank line")
    folder = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    deliver()
