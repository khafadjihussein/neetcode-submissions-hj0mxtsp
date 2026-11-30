class Solution:
     def minEatingSpeed(self, piles: List[int], h: int) -> int:
        import math
        n = len(piles)
        def hourstoeat(k):
            time = 0
            for i in range(n):
                time += math.ceil(piles[i] / k)
            return time
        l, r = 1, max(piles)
        while l <= r:
            k = (l + r) // 2
            if hourstoeat(k) == h:
                return k
            elif hourstoeat(k) < h:
                l = k + 1
            else:
                r = k - 1
        if hourstoeat(k) > h:
            return k - 1
        else:
            return k
        




