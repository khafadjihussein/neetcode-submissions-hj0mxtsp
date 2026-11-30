class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        n = len(nums)
        seen = set()
        for i in nums:
            while i in seen:
                nums.remove(i)
            seen.add(i)
        k = len(nums)
        return k
        