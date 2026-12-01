class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        n = len(temperatures)
        res = [0]*n
        for i, x in enumerate(temperatures):
            while stack and stack[-1][1] < x:
                j, k = stack.pop()
                res[j] = i - j


            
            stack.append([i, x])
        return res
        