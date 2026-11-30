class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        n = len(nums)
        
        for i in range(n):
            if nums[i] == val:
                nums = nums[:i] + nums[i+1:]

        return len(nums)
        