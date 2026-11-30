class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # make a hash set of s1, if a fixed sliding window matches then treu
        hash_set1 = {}
        for char in range(len(s1)):
            hash_set1[s1[char]] = 1 + hash_set1.get(s1[char], 0)
        left = 0
        right = len(s1) - 1
        hash_set2 = {}
        for char in range(left, right + 1):
            hash_set2[s2[char]] = 1 + hash_set2.get(s2[char], 0)
        while right < len(s2):
            if hash_set1.items() == hash_set2.items():
                return True
            else:
                hash_set2[s2[right]] -= 1
                hash_set2[s2[left]] -= 1
                left += 1
                right += 1
                if right < len(s2):
                    hash_set2[s2[right]] = 1 + hash_set2.get(s2[right], 0)
                if left in range(len(s2)):
                    hash_set2[s2[left]] = 1 + hash_set2.get(s2[left], 0)
        return False



            

        