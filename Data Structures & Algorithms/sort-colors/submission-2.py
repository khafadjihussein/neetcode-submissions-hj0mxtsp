class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        from collections import Counter
        Freq = Counter(nums)
        nums[:Freq[0]] = [0]*Freq[0]
        nums[Freq[0]:Freq[1]] = [1]*Freq[1]
        nums[(Freq[0]+Freq[1]):] = [2]*Freq[2]
        return nums
            