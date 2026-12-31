"""LeetCode 3541: Find Most Frequent Vowel and Consonant."""


class Solution:
    VOWELS = {"a", "e", "i", "o", "u"}

    def maxFreqSum_two_pass(self, s: str) -> int:
        # First count every character, then find the largest vowel and
        # consonant frequencies from the completed frequency table.
        # Time: O(n + k), Space: O(k), where k is the number of distinct letters.
        # With only lowercase English letters, k <= 26, so auxiliary space is O(1).
        freq = {}

        for char in s:
            freq[char] = freq.get(char, 0) + 1

        max_vowel = 0
        max_consonant = 0

        for char, count in freq.items():
            if char in self.VOWELS:
                max_vowel = max(max_vowel, count)
            else:
                max_consonant = max(max_consonant, count)

        return max_vowel + max_consonant

    def maxFreqSum_one_pass(self, s: str) -> int:
        # Update the character count and its category maximum as each
        # character is read, so there is no second scan of the frequency table.
        # Time: O(n), Space: O(k), where k is the number of distinct letters.
        # With only lowercase English letters, k <= 26, so auxiliary space is O(1).
        freq = {}
        max_vowel = 0
        max_consonant = 0

        for char in s:
            freq[char] = freq.get(char, 0) + 1
            if char in self.VOWELS:
                max_vowel = max(max_vowel, freq[char])
            else:
                max_consonant = max(max_consonant, freq[char])

        return max_vowel + max_consonant

    def maxFreqSum(self, s: str) -> int:
        # LeetCode entry point using the one-pass approach.
        return self.maxFreqSum_one_pass(s)
