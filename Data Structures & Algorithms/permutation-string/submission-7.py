class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        ''' go through s1 and build a freq dictionary counter, 
        then slide thru s2 with a window of length s1 and if its dict counter
        matches that then true else false '''
        n = len(s1)
        l = 0
        r = n - 1
        if len(s1) > len(s2):
            return False
        freq_s1 = defaultdict(int)
        freq_s2 = defaultdict(int)
        for i in range(n):
            freq_s1[s1[i]] += 1
            if i < n - 1:
                freq_s2[s2[i]] += 1
        while r < len(s2):
            freq_s2[s2[r]] += 1
            if freq_s1 == freq_s2:
                return True
            freq_s2[s2[l]] -= 1
            if freq_s2[s2[l]] == 0:
                del freq_s2[s2[l]]
            l += 1
            r += 1
        return False


        