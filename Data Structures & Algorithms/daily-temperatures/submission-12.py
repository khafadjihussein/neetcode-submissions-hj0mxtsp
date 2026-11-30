class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        
        n = len(temperatures)
        Output = [0]*n
        '''keep appending stack with decreasing temperatures, once we reach a high
        er temperature we start popping elements in stack that have assigned 
        i and t, label the stack index to append the output of same stack index
        as current index minus stack index '''
        for i, t in enumerate(temperatures):
            while stack and t > stack[-1][1]:
                j, _ = stack.pop()
                Output[j] = i - j
            
            stack.append([i, t])
        return Output





        