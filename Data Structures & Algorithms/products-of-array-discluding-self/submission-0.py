class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        Output = [1]*len(nums)
        for i in range(len(nums)):
            if i == 0:
                Output[i] = 1
            else:
                for x in range(i):
                    Output[i] *= nums[x] 
            if i == len(nums):
                Output[i] = Output [i]
            else:
                for y in range(i+1, len(nums)):
                    Output[i] *= nums[y] 
        return Output
        
        
            
