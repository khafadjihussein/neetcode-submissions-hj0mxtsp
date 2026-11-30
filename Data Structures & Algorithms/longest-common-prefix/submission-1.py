class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        n = len(strs)
        l = min(strs)
        k = len(l)
        for i in range(k):
            for j in range(n):
                if strs[j][i] != strs[j-1][i]:
                    return strs[0][:i]
        return l
                
                
            
        