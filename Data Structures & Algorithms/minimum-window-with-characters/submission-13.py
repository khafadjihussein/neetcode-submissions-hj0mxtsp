class Solution:
    def minWindow(self, s: str, t: str) -> str:
        ''' approach is the same as checking a substring exists except we try shrink it
        from the left side when we arrive at that substring until it becomes invalid 
        we check its invalid if our frequency count minus left pointer becomes less than
        the same character in t - have this in a while loop then keep going thru r
        
        
        
        how to check the windows are atleast equal or more: for k,v in freqt.items() if 
        freqs[k] >= v then valid'''
        if len(t) > len(s):
            return ""
        freqt = defaultdict(int)
        freqs = defaultdict(int)
        n = len(t)
        for i in range(n):
            freqt[t[i]] += 1
            freqs[s[i]] += 1
        l = 0
        if freqt == freqs:
            return s[0:n]      
        def valid_check(freqt, freqs):
            for k, v in freqt.items():
                if freqs[k] < v:
                    return False
            return True 
        res = s[0:len(s) + 1]
        for r in range(n, len(s)):
            freqs[s[r]] += 1
            while valid_check(freqt, freqs):
                # whilst substring is found, check if left index is last one to increment
                if freqs[s[l]] == freqt[s[l]]:
                    print("window:", s[l:r+1])
                    print(dict(freqt), dict(freqs))
                    print("res1", res)
                    if (r - l + 1) < len(res):
                        res = s[l:r+1]
                    print("res2", res)
                    print("UPDATE RES from", res, "to", s[l:r+1])
                freqs[s[l]] -= 1
                if freqs[s[l]] == 0:
                    del freqs[s[l]]
                l += 1
        if l == 0 and freqs != freqt:
            return ""
        print("FINAL RES:", res)
        return res



         
        