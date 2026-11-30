class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        charfreq = {}
        for i in s:
            charfreq[i] = charfreq.get(i, 0) + 1
        mainchar = max(charfreq, key=charfreq.get)

        l, r = 0, 0
        n=len(s)
        res= 0
        numbers = []


        while r < n:
            while len(numbers) > k:
                l += 1
            if s[r] != mainchar:
                numbers.append(s[r])
            else:
                res = max(res, r - l + 1)
                r += 1
        return res

                

            
            
        