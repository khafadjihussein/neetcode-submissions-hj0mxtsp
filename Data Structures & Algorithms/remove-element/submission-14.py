class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        n = len(nums)
        k =  0
        for i in nums:
            if i != val:
                nums[k] = i
                k += 1
        return nums[:k]
        

        