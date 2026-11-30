class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        count = 0
        n = len(max(strs, key=lambda x: len(x)))
        k = len(strs)
        for i in range(n):
            for j in range(k):
                if j[:i] != (j-1)[:i]:
                    return j[:i-1]

        