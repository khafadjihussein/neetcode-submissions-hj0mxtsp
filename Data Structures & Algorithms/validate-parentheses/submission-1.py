class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        KeyMap = { ')': '(',
        ']' : '[',
        '}' : '{'
            }
        for c in s:
            if c in KeyMap:
                if stack and stack[-1] == KeyMap[c]:
                    stack.pop()
                else: return False
            else:
                stack.append(c)
        return not stack

        