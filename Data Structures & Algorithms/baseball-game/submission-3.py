class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []
        for i in operations:
            if stack and i == 'C':
                stack.pop()
            elif i == 'D':
                stack.append(2*int(stack[-1]))
            elif i == '+':
                stack.append(stack[-2]+stack[-1])
            else:
                stack.append(i)
        print(stack)
        return sum(stack)
        