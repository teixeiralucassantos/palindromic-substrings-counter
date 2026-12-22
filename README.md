# palindromic-substrings-counter

Counting (and listing) every palindromic substring of a string,
built entirely from scratch via center expansion - O(n^2) time
and O(1) extra space per center, instead of the O(n^3) an
exhaustive "check every substring" scan would need.

## Decisions worth knowing

- **Every palindrome has a center**, either a single character
  (for odd-length palindromes) or the gap between two adjacent
  characters (for even-length ones) - so trying all `2n - 1`
  possible centers and expanding outward from each one, for as
  long as the characters on both sides keep matching, finds every
  palindromic substring exactly once. No two different centers can
  ever produce the same substring span, since a given span has
  exactly one center by construction.
- **Each expansion step that still matches is itself a distinct,
  valid palindrome** - not just the longest one found from that
  center. Expanding from the center of `"aaa"` collects both the
  single middle `"a"` and the full `"aaa"`, each counted
  separately, which is why `"aaa"` has 6 palindromic substrings in
  total (three single characters, two overlapping `"aa"` pairs,
  and the whole string), not just 1.
- **`count_palindromic_substrings` and `list_palindromic_substrings`
  share the same center-expansion logic**, just collecting a count
  versus the actual substring text - kept in sync by both relying
  on the same `_expand_around_center` helper rather than
  duplicating the expansion logic.

## Usage

```python
from palindromic_substrings_counter import count_palindromic_substrings, list_palindromic_substrings

count_palindromic_substrings("aaa")   # 6
list_palindromic_substrings("aba")    # ["a", "b", "a", "aba"]
```

## Tests

`pytest` (9 tests) plus an end-to-end demo: a DNA-motif-search
scenario, the classic textbook examples, degenerate cases, and 200
random strings matched against a brute-force O(n^3) substring
scan.

- `test_many_random_strings_match_an_exhaustive_substring_scan` is
  the strongest available correctness check - confirming the
  center-expansion approach finds exactly the same count as
  checking every possible substring directly, with no double-
  counting and nothing missed.

## Known limitations

- This counts and lists every occurrence of every palindromic
  substring, including duplicates found at different positions
  (by design, matching the standard formulation of this problem);
  it does not deduplicate identical substring *text* found at
  different positions.
- `list_palindromic_substrings` returns substrings in the order
  their centers were visited (left to right, odd centers before
  even centers at each position), not sorted by length or
  position.
