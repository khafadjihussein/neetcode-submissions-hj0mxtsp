class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        n = len(nums)
        from collections import defaultdict
        freq = defaultdict(int)
        for i in nums:
            freq[i] += 1
        res = []
        for i, j in freq.items():
            if j > n//3:
                res.append(i)
        return res
        