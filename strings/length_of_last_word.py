"""LeetCode 58: Length of Last Word.

Given a string containing words and spaces, return the length of its last word.
"""


class Solution:
    def lengthOfLastWord_builtin(self, s: str) -> int:
        # split() removes leading, trailing, and repeated whitespace for us.
        # Time: O(n), Space: O(n) for the list of words.
        return len(s.split()[-1])

    def lengthOfLastWord_forward(self, s: str) -> int:
        # Track the most recent run of non-space characters while scanning once.
        # Time: O(n), Space: O(1).
        last_word_length = 0
        current_word_length = 0

        for char in s:
            if char == " ":
                if current_word_length > 0:
                    last_word_length = current_word_length
                    current_word_length = 0
            else:
                current_word_length += 1

        # The final word may end at the end of the string.
        return current_word_length or last_word_length

    def lengthOfLastWord_backward(self, s: str) -> int:
        # Skip trailing spaces, then count characters in the last word.
        # Time: O(n) in the worst case, Space: O(1).
        index = len(s) - 1

        while index >= 0 and s[index] == " ":
            index -= 1

        length = 0
        while index >= 0 and s[index] != " ":
            length += 1
            index -= 1

        return length

    def lengthOfLastWord_two_loops(self, s: str) -> int:
        # First locate the end of the last word, then count back to its start.
        # Time: O(n) in the worst case, Space: O(1).
        index = len(s) - 1

        while index >= 0 and s[index] == " ":
            index -= 1

        end = index
        while index >= 0 and s[index] != " ":
            index -= 1

        return end - index

    def lengthOfLastWord(self, s: str) -> int:
        # Scan backward once, ignoring trailing spaces and counting the last word.
        # Time: O(n) in the worst case, Space: O(1).
        length = 0

        for i in range(len(s) - 1, -1, -1):
            if s[i] != " ":
                length += 1
            elif length > 0:
                break

        return length
