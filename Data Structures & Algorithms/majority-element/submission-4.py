class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        from collections import Counter
        return max(nums, key=Counter.nums)
        