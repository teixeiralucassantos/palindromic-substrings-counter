import random

from palindromic_substrings_counter import count_palindromic_substrings, list_palindromic_substrings


def _brute_force_count(s):
    n = len(s)
    count = 0
    for i in range(n):
        for j in range(i, n):
            substring = s[i : j + 1]
            if substring == substring[::-1]:
                count += 1
    return count


class TestCountPalindromicSubstrings:
    def test_no_repeated_characters(self):
        assert count_palindromic_substrings("abc") == 3

    def test_all_same_character(self):
        assert count_palindromic_substrings("aaa") == 6

    def test_an_empty_string(self):
        assert count_palindromic_substrings("") == 0

    def test_a_single_character(self):
        assert count_palindromic_substrings("a") == 1

    def test_a_mixed_example(self):
        assert count_palindromic_substrings("aba") == 4  # a, b, a, aba


class TestListPalindromicSubstrings:
    def test_every_listed_entry_is_a_genuine_palindrome(self):
        for substring in list_palindromic_substrings("abacaba"):
            assert substring == substring[::-1]

    def test_the_list_length_matches_the_count(self):
        s = "aaa"
        assert len(list_palindromic_substrings(s)) == count_palindromic_substrings(s)

    def test_repeated_substrings_at_different_positions_both_appear(self):
        assert sorted(list_palindromic_substrings("aaa")) == sorted(
            ["a", "a", "a", "aa", "aa", "aaa"]
        )


class TestRandomStressAgainstBruteForce:
    def test_many_random_strings_match_an_exhaustive_substring_scan(self):
        """The core correctness property: the center-expansion
        count must match a brute-force scan over every possible
        substring - confirming that expanding from all 2n-1
        centers finds exactly the palindromic substrings a direct
        check would find, with no double-counting and nothing
        missed."""
        rng = random.Random(1)
        for _ in range(200):
            s = "".join(rng.choice("ab") for _ in range(rng.randint(0, 10)))
            assert count_palindromic_substrings(s) == _brute_force_count(s)
            assert len(list_palindromic_substrings(s)) == count_palindromic_substrings(s)
