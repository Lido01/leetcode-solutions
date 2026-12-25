class Solution:
    def relativeSortArray(self, arr1: list[int], arr2: list[int]) -> list[int]:
        n = len(arr1)
        m = len(arr2)
        results = []

        for j in range(m):
            for i in range(n):
                if arr1[i] == arr2[j]:
                    results.append(arr1[i])

        leftovers = []
        for i in range(n):
            if arr1[i] not in arr2:
                leftovers.append(arr1[i])

        leftovers.sort()
        results.extend(leftovers)

        return results
