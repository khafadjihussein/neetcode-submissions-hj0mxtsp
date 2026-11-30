class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        FreqMap = {}
        for i in nums:
            if i in FreqMap.keys():
                FreqMap[i] += 1
            else: FreqMap[i] = 1
        sorted_dict = dict(sorted(FreqMap.items(), key= lambda item: item[1], reverse=True))
        return list(sorted_dict.keys())[:k-1]
