class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        prevAnagram = [] #value: index
        output = []
        for n in strs:
            for x in prevAnagram:
                if sorted(n) == sorted(x):
                    ''.join(x, n)
                    output.append([x, n])
                else:
                    output.append(n)
            
        prevAnagram.append(n)
        print(output)    
                
