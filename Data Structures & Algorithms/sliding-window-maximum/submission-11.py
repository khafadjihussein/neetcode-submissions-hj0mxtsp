class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        ''' use sliding window, set up initial window, find max integer
        return it, slide across the window repeatedly checking if the next
        integer is bigger than our current integer until we reach the end '''
        n = len(nums)
        res = []
        maxnum = max(nums[:k])
        l = 0
        
        for i in range(k-1, n):
            if maxnum == nums[l-1]:
                if k > 1:
                    maxnum = max(nums[l], nums[i-1])
                else:
                    maxnum = nums[l]
            maxnum = max(nums[i], maxnum, nums[l])
            res.append(maxnum)
            l += 1
        return res

        
        