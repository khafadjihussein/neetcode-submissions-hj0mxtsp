class MyQueue:

    def __init__(self):
        fi = self.fo = []
        fo = self.fi = []
        

    def push(self, x: int) -> None:
        if not self.fo:
            self.fi.append(x)
        else:
            while self.fo:
                self.fi.append(self.fo.pop())
                self.fi.append(x)

    def pop(self) -> int:
        while self.fi:
            self.fo.append(self.fi.pop())

        return self.fo.pop()
        
        

    def peek(self) -> int:
        while self.fi:
            self.fo.append(self.fi.pop())
        return self.fo[-1]
        

    def empty(self) -> bool:
        if not self.fi and not self.fo:
            return False
        else:
            return True
        


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()