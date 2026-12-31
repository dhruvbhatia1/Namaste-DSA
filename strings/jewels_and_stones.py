"""LeetCode 771: Jewels and Stones."""


class Solution:
    def numJewelsInStones_brute_force(self, jewels: str, stones: str) -> int:
        # Compare each stone with every jewel. Stop once it matches.
        # Time: O(len(jewels) * len(stones)), Space: O(1).
        count = 0

        for stone in stones:
            for jewel in jewels:
                if stone == jewel:
                    count += 1
                    break

        return count

    def numJewelsInStones_set(self, jewels: str, stones: str) -> int:
        # A set gives average O(1) membership checks for each stone.
        # Time: O(len(jewels) + len(stones)), Space: O(len(jewels)).
        # The alphabet is fixed (at most 52 English letters), so space is O(1).
        jewel_set = set(jewels)
        count = 0

        for stone in stones:
            if stone in jewel_set:
                count += 1

        return count

    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        # LeetCode entry point using the set-based approach.
        return self.numJewelsInStones_set(jewels, stones)
