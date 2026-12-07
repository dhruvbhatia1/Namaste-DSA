#136
class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        result = 0
        for num in nums:
            result ^= num
        return result

    def singleNumber_set(self, nums: list[int]) -> int:
        num_set = set()
        for num in nums:
            if num in num_set:
                num_set.remove(num)
            else:
                num_set.add(num)
        return num_set.pop()
    def singleNumber_hashmap(self, nums: list[int]) -> int:
        num_count = {}
        for num in nums:
            if num in num_count:
                num_count[num] += 1
            else:
                num_count[num] = 1
        for num, count in num_count.items():
            if count == 1:
                return num

nums = [4,1,2,1,2]
solution = Solution()
print(solution.singleNumber(nums))
