class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        n = len(nums)
        k = []
        for i in nums:
            if i != val:
                k.append(i)
        print(k)

        return k
        