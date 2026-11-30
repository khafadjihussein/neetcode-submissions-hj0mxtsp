class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        from collections import Counter
        return most_common(nums)
        