class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        if len(nums) == 1:
            return 1
        seen = set(nums)
        count = 1
        results = []
        for i in nums:
            if i - 1 in seen:
                count += 1
            else:
                results.append(count)
                count = 1
        results.append(count)
        return (max(results))



        