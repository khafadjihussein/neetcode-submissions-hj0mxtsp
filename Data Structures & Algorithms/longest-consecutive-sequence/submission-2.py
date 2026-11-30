class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        if len(nums) == 1:
            return 1
        seen = set(nums)
        count = 1
        results = []
        for i in range(1, len(nums)):
            if i == len(nums) - 1:
                if (nums[i] - 1) in seen:
                    count += 1
                    results.append(count)
                else:
                    results.append(count)
            if nums[i] - 1 in seen:
                count += 1
                if nums[i] == max(seen):
                    results.append(count)
            else:
                results.append(count) 
                count = 1
        return max(results)



        