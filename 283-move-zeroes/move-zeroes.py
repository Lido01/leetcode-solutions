class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        write = 0

        for number in nums:
            if number != 0:
                nums[write] = number
                write += 1

        while write < len(nums):
            nums[write] = 0
            write += 1