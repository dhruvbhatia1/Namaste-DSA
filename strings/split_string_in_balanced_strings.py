"""LeetCode 1221: Split a String in Balanced Strings."""


class Solution:
    def balancedStringSplit_counting_lr(self, s: str) -> int:
        # Count L and R as we scan. Every time their counts match, we have
        # found one balanced substring and can start counting the next one.
        # Time: O(n), Space: O(1).
        left = right = counter = 0

        for letter in s:
            if letter == "L":
                left += 1
            else:
                right += 1

            if left == right:
                counter += 1

        return counter

    def balancedStringSplit_balance(self, s: str) -> int:
        # Increase balance for L and decrease it for R. A balance of zero
        # means the current substring has equal numbers of L and R.
        # Time: O(n), Space: O(1).
        balance = 0
        counter = 0

        for letter in s:
            if letter == "L":
                balance += 1
            else:
                balance -= 1

            if balance == 0:
                counter += 1

        return counter

    def balancedStringSplit(self, s: str) -> int:
        # LeetCode entry point using the balance approach.
        return self.balancedStringSplit_balance(s)
