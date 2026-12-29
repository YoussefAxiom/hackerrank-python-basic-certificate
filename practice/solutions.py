"""Python (Basic) skill set, written as small tested functions.

Covers the areas the HackerRank Python (Basic) test checks:
arithmetic, conditionals, loops, strings, lists, dictionaries and functions.
"""


def fizz_buzz(n: int) -> list[str]:
    """Return the FizzBuzz sequence from 1 to n."""
    out = []
    for i in range(1, n + 1):
        if i % 15 == 0:
            out.append("FizzBuzz")
        elif i % 3 == 0:
            out.append("Fizz")
        elif i % 5 == 0:
            out.append("Buzz")
        else:
            out.append(str(i))
    return out


def is_palindrome(text: str) -> bool:
    """True when the text reads the same forwards and backwards, ignoring case and spaces."""
    cleaned = "".join(ch.lower() for ch in text if ch.isalnum())
    return cleaned == cleaned[::-1]


def second_largest(numbers: list[int]):
    """Second largest distinct value, or None when there is not one."""
    unique = sorted(set(numbers), reverse=True)
    return unique[1] if len(unique) > 1 else None


def word_frequencies(text: str) -> dict:
    """Count words case-insensitively, ignoring punctuation."""
    counts = {}
    for raw in text.split():
        word = "".join(ch for ch in raw.lower() if ch.isalnum())
        if word:
            counts[word] = counts.get(word, 0) + 1
    return counts


def merge_intervals(intervals):
    """Merge overlapping intervals, sorted by start."""
    if not intervals:
        return []
    ordered = sorted(intervals)
    merged = [ordered[0]]
    for start, end in ordered[1:]:
        last_start, last_end = merged[-1]
        if start <= last_end:
            merged[-1] = (last_start, max(last_end, end))
        else:
            merged.append((start, end))
    return merged


def running_total(numbers):
    """Cumulative sum of the list."""
    total = 0.0
    out = []
    for n in numbers:
        total += n
        out.append(total)
    return out
