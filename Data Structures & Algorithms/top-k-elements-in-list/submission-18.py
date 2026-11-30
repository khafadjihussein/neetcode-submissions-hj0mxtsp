class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        KeyMap = {}
        for num in nums:
            if num in KeyMap:
                KeyMap[num] += 1
            else: KeyMap[num] = 1
        KeyMap.items().sort(reverse=True)
        return list(KeyMap.values()[:k])

        
