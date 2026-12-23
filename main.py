"""A text to the boss: late, because the cat is on my shoes.

Writes the excuse to /output/entry.txt (set OUTPUT_DIR to write somewhere else).
"""

from os import environ
from pathlib import Path

EXCUSE = (
    "Sorry, I'll miss the 9:00 meeting. My cat's on my shoes and won't move. "
    "I went for my other pair. There's a cat on those too. I have one cat."
)
MUST_NAME = ("cat", "shoes", "won't move")  # off the subject loses to any excuse on it


def check(text: str) -> str:
    """The gate takes at most 159 characters on one line."""
    if len(text) > 159 or text != " ".join(text.split()):
        raise SystemExit(f"not a clean single line under 160 characters ({len(text)})")
    if not all(word in text for word in MUST_NAME):
        raise SystemExit("the excuse has lost the cat, the shoes or the standoff")
    return text


def main() -> None:
    target = Path(environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(check(EXCUSE).encode("utf-8"))


if __name__ == "__main__":
    main()
