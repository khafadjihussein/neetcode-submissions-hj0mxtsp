class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        numstack = []
        ops = ['+', '-', '*', '/']
        for i in tokens:
            if i not in ops:
                numstack.append(int(i))
            elif i == '-':
                numstack.append(numstack.pop(-2) - numstack.pop())
            elif i == '+':
                numstack.append(numstack.pop(-2) + numstack.pop())
            elif i == '/':
                numstack.append(int(numstack.pop(-2) / numstack.pop()))
            elif i == '*':
                numstack.append(numstack.pop(-2) * numstack.pop())
        return numstack[-1]
            
        
        