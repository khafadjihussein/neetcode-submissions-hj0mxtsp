class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        """have a sliding window, keep shifting until
        r is closer than the integer after it
        or abs x - l is greater than the integer after r"""

        l, r = 0, k - 1
        n = len(arr)
        while r < n:
            if r != n - 1 and abs(nums[l]-x) > abs(nums[r+1]-x):
                return nums[l:r+1]
            else:
                l += 1
                r += 1
        return nums[n-k:n-1]
        