"""Counting (and listing) every palindromic substring of a string,
built from scratch via center expansion: every palindrome has a
center - either a single character (odd length) or the gap between
two characters (even length) - so trying all 2n-1 possible centers
and expanding outward from each one finds every palindromic
substring in O(n^2) time, without needing the O(n^2) space a
full DP table would use."""

from __future__ import annotations

__all__ = ["count_palindromic_substrings", "list_palindromic_substrings"]


def _expand_around_center(s: str, left: int, right: int) -> list[tuple[int, int]]:
    """Expands outward from the gap between indices `left` and
    `right` (which are equal for an odd-length center, and one
    apart for an even-length center) for as long as the characters
    on both sides keep matching, collecting the (start, end)
    bounds of every palindromic substring found along the way -
    every expansion step that still matches is itself a valid,
    distinct palindrome, not just the longest one.
    """
    spans = []
    while left >= 0 and right < len(s) and s[left] == s[right]:
        spans.append((left, right))
        left -= 1
        right += 1
    return spans


def count_palindromic_substrings(s: str) -> int:
    """Returns the total number of palindromic substrings of `s`,
    counting each occurrence separately (so `"aaa"` has 6: three
    single characters, two overlapping `"aa"` pairs, and the whole
    string).

    Every one of the `2n - 1` possible centers (`n` single-
    character centers plus `n - 1` between-character centers) is
    expanded independently, and the total spans found across all
    of them is the answer - no two different centers can ever
    produce the exact same substring span, since a given span has
    exactly one center.
    """
    total = 0
    for i in range(len(s)):
        total += len(_expand_around_center(s, i, i))
        total += len(_expand_around_center(s, i, i + 1))
    return total


def list_palindromic_substrings(s: str) -> list[str]:
    """Returns every palindromic substring of `s` as a list of
    strings, including repeats of the same substring text found at
    different positions (so `"aaa"` produces `["a", "a", "a",
    "aa", "aa", "aaa"]` - six entries, one per span, matching
    `count_palindromic_substrings`).
    """
    results: list[str] = []
    for i in range(len(s)):
        for left, right in _expand_around_center(s, i, i):
            results.append(s[left : right + 1])
        for left, right in _expand_around_center(s, i, i + 1):
            results.append(s[left : right + 1])
    return results
