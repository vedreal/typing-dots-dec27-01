"""Typing Dots, Then Nothing: write the one-liner to /output/entry.txt."""

import os

LINE = "Dots gone, nails still wet: I typed 'no worries!!' with one knuckle, like a calm person."


def validate(line: str) -> None:
    # Kit gate: exactly one non-empty line of 1-140 characters.
    assert 1 <= len(line) <= 140
    assert line.strip() == line and "\n" not in line


def main() -> None:
    validate(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        # Local runs outside the grader sandbox may not allow /output.
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
