#485
class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        max_count = 0
        count = 0
        for num in nums:
            if num == 1:
                count += 1
            else:
                max_count = max(max_count, count)
                count = 0
        return max(max_count, count)


nums = [1,1,0,1,1,1]
solution = Solution()
print(solution.findMaxConsecutiveOnes(nums))