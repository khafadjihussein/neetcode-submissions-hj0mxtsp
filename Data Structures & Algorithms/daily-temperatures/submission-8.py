class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        stack = []
        result = [0]*n
        for i, x in enumerate(temperatures):
            while stack and temperatures[x] > stack[-1][1]:
                result[stack[-1][0]] = i - stack[-1][0]
                stack.pop()

            
            stack.append([i, x])
        return result








        
        