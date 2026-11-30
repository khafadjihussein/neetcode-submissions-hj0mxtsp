class Solution:
    def isPalindrome(self, s: str) -> bool:
        left, right = 0, len(s) - 1
        while right > left:
            if not s[right].isalpha():
                right -= 1
            if not s[left].isalpha():
                left += 1
            if not s[left].lower() == s[right].lower():
                return False
            else:
                right -= 1
                left += 1
        return True

            
         
        