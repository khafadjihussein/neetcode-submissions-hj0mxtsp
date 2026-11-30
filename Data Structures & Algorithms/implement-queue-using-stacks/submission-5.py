class MyQueue:

    def __init__(self):
        self.pi = []
        self.po = []
        

    def push(self, x: int) -> None:
        self.pi.append(x)
        

    def pop(self) -> int:
        if not self.po:
            while self.fi:
                self.po.append(self.pi.pop())
        return self.po.pop()
        

    def peek(self) -> int:
        if not self.po:
            while self.pi:
                self.po.append(self.pi.pop())
        return self.po[-1]
    def empty(self) -> bool:
        return not (self.pi or self.po)
        


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()