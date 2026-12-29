#!/usr/bin/env python3
"""Run each exercise on a small input and print what it actually returns."""

import exercises

TEXT = "The cat and the hat. The CAT sat!"
SCORES = {"Aya": 92, "Bassem": 74, "Carim": 92, "Dina": 85}
VALUES = ["12", "seven", "30", None, "45.5", "-7"]
NUMBERS = [1, 2, 3, 4, 5, 6]
ROWS = [("Aya", 92), ("Bassem", 74), ("Carim", 92)]


def main():
    print("count_words:", exercises.count_words(TEXT))
    print("top_n(2):", exercises.top_n(SCORES, 2))
    numbers, dropped = exercises.parse_ints(VALUES)
    print(f"parse_ints: kept {numbers}, dropped {dropped}")
    print("evens_squared:", exercises.evens_squared(NUMBERS))
    print("merge_totals:", exercises.merge_totals({"a": 1, "b": 2}, {"b": 3, "c": 4}))
    print("format_table:")
    print(exercises.format_table(ROWS))


if __name__ == "__main__":
    main()
