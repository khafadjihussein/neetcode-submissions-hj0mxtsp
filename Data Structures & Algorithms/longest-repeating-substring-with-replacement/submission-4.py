class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        r = 1
        n = len(s)
        res = 1
        ''' plan is to iterate over the substring until length of substring
        minus k is greater than the majority character - can keep track of 
        majority character using a dictionary '''
        freq = defaultdict(int)
        freq[s[l]] = 1
        

        while r < n:
            freq[s[r]] += 1
            while (r-l+1) - k > max(freq.values()):
                freq[s[l]] -= 1
                l += 1
            res = max(res, r - l + 1)
            r += 1
        return res



                 

        


                

            
            
        