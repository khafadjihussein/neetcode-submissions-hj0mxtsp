class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # prefix
        n = len(nums)
        prefix = [nums[0]] + [1]*(n-1) 
        for i in range(1, n):
            prefix[i] = nums[i]*prefix[i-1]
        suffix = [1]*(n-1) + [nums[n-1]]
        for i in range(n-2, -1, -1):
            suffix[i] = nums[i]*suffix[i+1]
        res = [prefix[0]] + [1]*(n-2) + [suffix[n-1]]
        for i in range(1, n-1):
            res[i] = prefix[i-1]*suffix[i+1]
        return res
        
        
            
        
        
            
