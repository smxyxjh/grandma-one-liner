"""Grandma discovers the like button."""

from pathlib import Path

CHAR_BUDGET = 120
TARGET = Path("/output/entry.txt")
LINE = "Sweetheart, I liked your photo 14 times by accident. I meant every one. Who is this?"


def ensure_fits(message: str) -> str:
    assert message.strip() and len(message) <= CHAR_BUDGET, f"empty or over {CHAR_BUDGET} chars"
    return message


def run() -> None:
    text = ensure_fits(LINE)
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    run()
