class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        for i, x in enumerate(nums):
            j = (i + k)%n
            nums[i] = nums[j]

        