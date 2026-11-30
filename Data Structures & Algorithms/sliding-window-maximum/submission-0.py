class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        ''' use sliding window, set up initial window, find max integer
        return it, slide across the window repeatedly checking if the next
        integer is bigger than our current integer until we reach the end '''

        x = max(nums[:k])
        print(x)
        