class MinStack:

    def __init__(self):
        self.minstack = []
        self.stack = []
        

    def push(self, val: int) -> None:
        self.stack.append(val)
        if self.minstack and val <= self.minstack[-1]:
            self.minstack.append(val)
        if not self.minstack:
            self.minstack.append(val)
        

    def pop(self) -> None:
        x = self.stack.pop()
        if self.minstack[-1] == x:
            self.minstack.pop()

        

    def top(self) -> int:
        return self.stack[-1]
        

    def getMin(self) -> int:
        return self.minstack[-1]
        
