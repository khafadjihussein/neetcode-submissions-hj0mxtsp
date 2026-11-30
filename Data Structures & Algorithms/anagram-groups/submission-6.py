class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}  # Dictionary: key = sorted word, value = list of anagrams

        for word in strs:
            key = ''.join(sorted(word))  # Sort the letters to normalize anagrams
            if key not in groups:
                groups[key] = []
            groups[key].append(word)

        return list(groups.values())  # Return just the grouped anagrams
        