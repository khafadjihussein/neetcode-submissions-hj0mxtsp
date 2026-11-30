class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # reverse array, split it by index k then reverse each portion
        n = len(nums)
        nums = nums.reverse()
        k = k%n
        nums = nums[:k].reverse() + nums[k:].reverse()

        