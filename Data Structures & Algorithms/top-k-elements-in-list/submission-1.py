class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {} #key value
        for i in nums:
            if i not in freq:
                freq[i] = 0
        else: freq[i] += 1
        sorted_frequencies = list(int(sorted(freq.items(), key=lambda x: x[1], reverse=True)))
        output = (sorted_frequencies[:k])
        print(output)
