"""Your Pillow's Funniest One-Line Complaint About You.

One sentence, spoken by the pillow: a specific 3:12 a.m. grievance
(the cold-side flip, then drool on the rejected warm side) ending on
the punch word. Stdlib only; writes /output/entry.txt.
"""

import os

LINE = (
    "You flip me for the cold side at 3:12 a.m., then drool on the "
    "warm side you just rejected — pick a temperature and commit."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
