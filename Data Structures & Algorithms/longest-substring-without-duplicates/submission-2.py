class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        charSet = set()
        res = 0
        l, r = 0, 0
        if len(s) == 0:
            return 0
        while r <= len(s) - 1:
            while s[r] in charSet:
                charSet.remove(s[l])
                l += 1
            charSet.add(s[r])
            res = max(res, r-l + 1)
            r += 1
        return res
    



            
                
