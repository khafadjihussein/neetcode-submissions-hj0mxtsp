class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        ''' use sliding window, set up initial window, find max integer
        return it, slide across the window repeatedly checking if the next
        integer is bigger than our current integer until we reach the end '''
        n = len(nums)
        res = []
        maxnum = max(nums[:k])
        l = 0
        for i in range(k, n):
            if maxnum == nums[l-1]:
                maxnum = 0
            maxnum = max(nums[k], maxnum, nums[l])
            print(nums[k], maxnum, nums[l])
            res.append(maxnum)
            l += 1
        return res

        
        