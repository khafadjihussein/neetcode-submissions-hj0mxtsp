class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        n = len(nums2) - 1
        for i in range(n):
            if nums2[i] >= nums1[i]:
                x = nums2.pop(i)
                nums1.insert(i, x)
        
        