class Solution(object):
    def smallerNumbersThanCurrent(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        size = len(nums)
        # result = []
        result = [0] * size  # Creates [0, 0, 0, ...] of length n
        for i in range(size):
            count = 0
            
            j = 0
            while j < size:
                # j = 1
                if nums[i] > nums[j]:
                    count += 1
                j += 1

            result[i] = count
        return result

        