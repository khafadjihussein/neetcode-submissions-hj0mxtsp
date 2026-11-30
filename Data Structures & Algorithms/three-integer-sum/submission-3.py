class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        seen = set()
        """iterate through array,"""
        nums.sort()
        n = len(nums)
        for i in range(n):
            l, r = 0, n-1
            while l < r:
                if nums[i] + nums[r] + nums[l] == 0:
                    if i == l:
                        l +=1
                    elif i == r:
                        r -= 1
                    else:
                        seen.add([nums[i], nums[r], nums[l]])

                elif nums[i] + nums[r] + nums[l] > 0:
                    r -= 1
                
                elif nums[i] + nums[r] + nums[l] < 0:
                    l +=1
        return seen
        