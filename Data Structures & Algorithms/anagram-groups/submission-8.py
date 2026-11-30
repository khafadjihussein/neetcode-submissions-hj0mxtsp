class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}
        for key in groups:
            groups[key] = [groups[key]]
        for i in strs:
            if ''.join(sorted(i)) in groups:
                groups[''.join(sorted(i))].append(i)
                
            else:
                groups[''.join(sorted(i))] = [i]
        return(list(groups.values()))



