class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        n = len(numbers)
        left, right = 0, n-1

        while (numbers[left] + numbers[right]) != target:
            if (numbers[left] + numbers[right]) > target:
                right -= 1

            else:
                left += 1
        
        return [left+1, right+1]
         