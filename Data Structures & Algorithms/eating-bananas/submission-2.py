class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # use binary search to choose a value k between 0 and the highest value
        # of piles
        # for k to be valid, for i in range(len) piles, 
        n = len(piles)
        def overall_time(k):
            time = {}
            overall_time = 0
            for i in range(n):
                k = piles[i] // time[i]
                if time[i] == 0:
                    time[i] = 1
                overall_time += time[i]
            return overall_time
        # we want overall_time(k) to be <= h
        l, r = 0, max(piles)
        while r >= l:
            k = (r+l) // 2
            if h > overall_time(k):
                l = k + 1
            elif h < overall_time(k):
                r = k - 1
            else:
                return k
        return k


            


        