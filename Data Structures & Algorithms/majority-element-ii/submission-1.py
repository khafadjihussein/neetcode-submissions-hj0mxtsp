class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        n = len(nums)
        from collections import Counter
        res= []
        freq = Counter(nums)
        for i in freq:
            if freq[i] > n // 3:
                res.append(i)
        return res
        