class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        for i, letter in enumerate(strs[0]):
            for word in strs[1:]:
                if i == len(word) or word[i] != letter:
                    return strs[0][:i]

        return strs[0]
