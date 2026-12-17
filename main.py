"""Write grandma's funniest text to /output/entry.txt."""

import os

LINE = "Sweetheart, I liked your photo 14 times by accident. I meant every one. Who is this?"


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
