class MinStack:

    def __init__(self):
        self.stack = []
        self.minstack = []
        

    def push(self, val: int) -> None:
        self.stack.append(val)
        if self.minstack and val < self.minstack[-1]:
            minstack.append(val)
        

    def pop(self) -> None:
        if self.stack:
            self.stack.pop()
        if self.stack[-1] == self.minstack[-1]:
            self.minstack.pop()
        

    def top(self) -> int:
        if self.stack:
            return int(self.stack[-1])
        

    def getMin(self) -> int:
        if self.minstack:
            return int(self.minstack[-1])
