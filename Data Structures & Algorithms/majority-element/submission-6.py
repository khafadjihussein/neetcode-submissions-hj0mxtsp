class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        from collections import Counter
        n = len(nums)
        for i in Counter(nums).values():
            if i >= n//2:
                return i
        