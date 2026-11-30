class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        freqs = {}
        n = len(s)
        res = 0
        for r in range(n):
            freqs[s[r]] = 1 + freqs.get(s[r], 0)
            inverted_items = [(v,k) for k,v in freqs.items()]
            max_freq = max(inverted_items)
            while r - left + 1 - int(max_freq[0]) > k:
                freqs[s[left]] -= 1
                left += 1
            res = max(res, r - left + 1)
        return res


                

            
            
        