#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You.

Prints the one-line performance review a houseplant would write about
its human caretaker -- honest about the watering, the light and the
neglect. Deterministic: the same line, every run.
"""

LINE = (
    "Annual review: watered only when I droop, parked in the darkest "
    "corner, introduced to guests as 'basically unkillable' \u2014 "
    "I've survived three years on spite and tap water."
)


def main() -> None:
    print(LINE)


if __name__ == "__main__":
    main()
