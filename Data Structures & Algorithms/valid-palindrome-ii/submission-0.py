class Solution:
    def validPalindrome(self, s: str) -> bool:
        l, r = 0, len(s) -1
        count = 0
        while l<=r:
            if s[r] != s[l] and count == 0:
                count = 1
                if s[r-1] == s[l]:
                    s = s[:r] + s[r+1:]
                elif s[l+1] == s[r]:
                    s = s[:l] + s[l+1:]
                else:
                    return False
            r -=1
            l +=1
        return True
        