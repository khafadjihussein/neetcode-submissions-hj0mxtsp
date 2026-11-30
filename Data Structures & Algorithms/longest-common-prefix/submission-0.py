class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        n = len(strs)
        k = len(strs[0])
        for i in range(k):
            for j in range(n):
                if strs[j][i] != strs[j-1][i]:
                    return strs[0][:i]
        return strs[0]
                
                
            
        