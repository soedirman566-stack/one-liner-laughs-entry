#!/usr/bin/env python3
"""One-Liner Laughs entry: write the joke line to /output/entry.txt.

The competition gate accepts UTF-8 text of 1 to 200 characters that is
not only white space, so the line is checked against that gate here and
the program refuses to emit anything outside it.
"""

from pathlib import Path

LINE_FILE = Path(__file__).with_name("line.txt")
OUTPUT_FILE = Path("/output/entry.txt")
MAX_CHARS = 200


def load_line() -> str:
    line = LINE_FILE.read_text(encoding="utf-8").strip()
    if not line:
        raise ValueError("line.txt holds no text")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} characters, over the {MAX_CHARS} gate")
    return line


def main() -> None:
    line = load_line()
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
