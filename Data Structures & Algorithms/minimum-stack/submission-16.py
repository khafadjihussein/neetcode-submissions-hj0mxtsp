class MinStack:

    def __init__(self):
        self.Minstack = []
        self.stack = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if not self.Minstack or self.Minstack[-1] >= val:
            self.Minstack.append(val)
        

    def pop(self) -> None:
        if self.stack:
            x = self.stack.pop()
            if x == self.Minstack[-1]:
                self.Minstack.pop()
        
        

    def top(self) -> int:
        if self.stack:
            return self.stack[-1]
        else:
            return None
        

    def getMin(self) -> int:
        if self.Minstack:
            return self.Minstack[-1]
        else:
            return None
        
