class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        if not strs:
            return ""
            
        # Assume the first string is the longest common prefix
        prefix = strs[0]
        
        for s in strs[1:]:
            # While the current string does not start with the prefix,
            # shorten the prefix by one character from the end
            while not s.startswith(prefix):
                prefix = prefix[:-1]
                if not prefix:
                    return ""
                    
        return prefix