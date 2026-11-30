class Solution:
    def minWindow(self, s: str, t: str) -> str:
        ''' approach is the same as checking a substring exists except we try shrink it
        from the left side when we arrive at that substring until it becomes invalid 
        we check its invalid if our frequency count minus left pointer becomes less than
        the same character in t - have this in a while loop then keep going thru r'''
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
            return s
        print(freqt, freqs)
        for i in range(n, len(s)):
            freqs[s[i]] += 1

         
        