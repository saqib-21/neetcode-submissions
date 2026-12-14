class MinStack:

    def __init__(self):
      self.stack=[]  

    def push(self, val: int) -> None:
        note = val
        if self.stack:
            note = min(val,self.stack[-1][1])
        self.stack.append((val,note))

    def pop(self) -> None:
        self.stack.pop()

    def top(self) -> int:
        return self.stack[-1][0]

    def getMin(self) -> int:
        return self.stack[-1][1]
