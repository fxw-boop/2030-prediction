"""The Funniest 2030 Prediction in One Line.

Writes one line: a funny, believable slice of ordinary life in 2030,
to /output/entry.txt. Gate: UTF-8 text of 1 to 160 characters.
"""

import os

LINE = (
    "In 2030, your fridge orders groceries and your car apologizes "
    "for traffic, but you still tell your alarm \"five more minutes\" "
    "— and it knows you're lying."
)


def main() -> None:
    line = LINE.strip()
    assert line == LINE and "\n" not in line, "entry must be one clean line"
    assert line.startswith("In 2030,"), "prediction must name the year"
    assert 1 <= len(line) <= 160, f"line is {len(line)} chars, gate is 1-160"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
