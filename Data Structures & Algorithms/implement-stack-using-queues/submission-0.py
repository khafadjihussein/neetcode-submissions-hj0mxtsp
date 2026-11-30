class MyStack:

    def __init__(self):
        import collections.deque
        self.q1 = deque()
        self.q2 = deque()          

    def push(self, x: int) -> None:
        self.q1.push(x)
        

    def pop(self) -> int:
        if not self.q2:
            while self.q1:
                self.q2.push(self.q1.pop())
        return self.q2.pop()
        

    def top(self) -> int:
        if not self.q2:
            while self.q1:
                self.q2.push(self.q1.pop())
        return self.q2.peek()        
        

    def empty(self) -> bool:
        return not (self.q1 or self.q2)
        


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()