class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        # have a left and right pointer
        # while above target decrement left, else increase right
        l = 0
        n = len(nums)
        res, currsum = 0, 0
        for r in range(n):
            currsum += nums[r]
            while target <= currsum:
                length = l + r - 1
                res = min(res, length)
                currsum -= nums[l]
                l += 1
            
        return res
                
        