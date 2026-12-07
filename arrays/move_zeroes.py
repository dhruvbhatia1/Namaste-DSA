#283
class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        zero_index = -1
        for i in range(len(nums)):
            if nums[i] == 0 and zero_index == -1:
                zero_index = i
            elif nums[i] != 0 and zero_index != -1:
                nums[zero_index], nums[i] = nums[i], nums[zero_index]
                zero_index += 1
        print(nums)


nums = [0,1,0,3,12]
solution = Solution()
solution.moveZeroes(nums)
num2 = [0,0,1]
solution.moveZeroes(num2)