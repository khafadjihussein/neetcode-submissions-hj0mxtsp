class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        r = 0
        n = len(s)
        seen = set()
        max_res = res = 0
        ''' keep moving right pointer and increase r and increase res until reach duplicate
        then when reach duplicate move l and remove seen and decrease res 
        by 1, max res calculated if we ensure we havent seen a duplicate '''
        while r < len(s):
            while s[r] in seen:
                seen.remove(s[l])
                l += 1
                seen.add(s[l])
                seen.add(s[r])
            seen.add(s[r])
            res = r - l + 1
            max_res = max(res, max_res)
            r += 1
        return max_res 



        