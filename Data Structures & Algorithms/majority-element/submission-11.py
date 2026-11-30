class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        from collections import defaultdict
        freq = defaultdict(int)
        for i in nums:
            freq[i] += 1
        return max(nums, key=lambda x: freq[x])
        