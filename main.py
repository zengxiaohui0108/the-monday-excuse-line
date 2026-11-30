#!/usr/bin/env python3
"""The Monday excuse line — make.fun entry."""

from pathlib import Path

ENTRY = "Mondays don't work for me — I spent the whole weekend updating, and now I need a weekend to recover from the update."


def save_entry(path: str = "/output/entry.txt") -> None:
    """Save the excuse where the runner can read it."""
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY + "\n", encoding="utf-8")


def main() -> None:
    print(ENTRY)
    try:
        save_entry()
    except OSError:
        pass


if __name__ == "__main__":
    main()
