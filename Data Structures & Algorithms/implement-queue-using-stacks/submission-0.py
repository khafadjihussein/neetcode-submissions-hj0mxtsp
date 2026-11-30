class MyQueue:

    def __init__(self):
        fi = self.stack1 = []
        fo = self.stack2 = []
        

    def push(self, x: int) -> None:
        if fo:
            fi.append(fo.pop())
            fo.append(x)
        else:
            fo.append(x)

    def pop(self) -> int:
        if fo:
            return fo.pop()
        

    def peek(self) -> int:
        if fi:
            return fi[0]
        elif fo:
            return fo[0]
        else:
            return
        

    def empty(self) -> bool:
        if not fi and not fo:
            return False
        else:
            return True
        


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()