"""Six small exercises, one per corner of Python (Basic).

Each function is written to be read: no clever one-liners where a plain loop says what
it means, and an explicit decision about what happens on bad input.
"""

from collections import Counter


def count_words(text):
    """Lower-case word counts, punctuation stripped from the ends of each word."""
    words = []
    for raw in text.split():
        word = raw.strip(".,!?;:\"'()[]").lower()
        if word:
            words.append(word)
    return dict(Counter(words))


def top_n(scores, n):
    """The n highest (name, score) pairs, ties broken by name so the order is stable."""
    ordered = sorted(scores.items(), key=lambda pair: (-pair[1], pair[0]))
    return ordered[:n]


def parse_ints(values):
    """Keep the values that are integers, drop the rest, and say how many were dropped."""
    numbers, dropped = [], 0
    for value in values:
        try:
            numbers.append(int(value))
        except (TypeError, ValueError):
            dropped += 1
    return numbers, dropped


def evens_squared(numbers):
    """Square of every even number, in the original order."""
    return [number * number for number in numbers if number % 2 == 0]


def format_table(rows, headers=("name", "score")):
    """A left-aligned table with a header rule, sized to the widest cell."""
    widths = []
    for column in range(len(headers)):
        cells = [str(row[column]) for row in rows] + [headers[column]]
        widths.append(max(len(cell) for cell in cells))
    line = "  ".join(header.ljust(width) for header, width in zip(headers, widths))
    rule = "  ".join("-" * width for width in widths)
    body = ["  ".join(str(cell).ljust(width) for cell, width in zip(row, widths)) for row in rows]
    return "\n".join([line, rule] + body)


def merge_totals(first, second):
    """Add two dicts of counts, summing the keys they share."""
    total = dict(first)
    for key, value in second.items():
        total[key] = total.get(key, 0) + value
    return total
