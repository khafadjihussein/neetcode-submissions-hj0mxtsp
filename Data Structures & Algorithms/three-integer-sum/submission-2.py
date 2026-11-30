class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        n = len(nums)
        res = []
        seen = set()
        for i in range(n):
            if i >= 0:
                return res
            l = i + 1
            r = n - 1
            while l<=r:
                k = nums[i] + nums[l] + nums[r]
                if k == 0:
                    if [nums[i], nums[l], nums[r]] not in seen:
                        seen.add([nums[i], nums[l], nums[r]])
                        res.append([nums[i], nums[l], nums[r]])
                    r -=1
                elif k > 0:
                    r -= 1
                else:
                    l += 1
            

    