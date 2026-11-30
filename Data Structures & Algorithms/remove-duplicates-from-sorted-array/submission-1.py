class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        n = len(nums)
        seen = set()
        for i in range(n):
            if nums[i] in seen:
                nums.remove(nums[i])
            seen.add(nums[i])
        k = len(nums)
        return k
        