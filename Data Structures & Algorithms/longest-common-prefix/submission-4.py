class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        count = 0
        n = len(max(strs, key=lambda x: len(x)))
        k = len(strs)
        for i in range(n):
            for j in range(k):
                if strs[j][:i] != strs[j-1][:i]:
                    return strs[j][:i-1]

        return ""
        