class MinStack:
    def __init__(self):
        self.minstack = []
        self.stack = []
        

    def push(self, val: int) -> None:
        self.stack.append(val)
        if not self.minstack:
            self.minstack.append(val)

        elif self.minstack and val <= self.minstack[-1]:
            self.minstack.append(val)
   

    def pop(self) -> None:
        if self.minstack and self.minstack[-1] == self.stack[-1]:
            return self.minstack.pop()
        return self.stack.pop()

       

    def top(self) -> int:
        return self.stack[-1]
        

    def getMin(self) -> int:
        if self.minstack:
            return self.minstack[-1]
