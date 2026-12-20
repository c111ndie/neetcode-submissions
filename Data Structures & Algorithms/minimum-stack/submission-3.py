class MinStack:

    def __init__(self):
        self.min_pre = []
        self.min_stack = []

    def push(self, val: int) -> None:
        if self.min_stack:
            self.min_pre.append(min(val, self.min_pre[-1]))
        else:
            self.min_pre.append(val)
        self.min_stack.append(val)

    def pop(self) -> None:
        self.min_pre.pop()
        self.min_stack.pop()

    def top(self) -> int:
        return self.min_stack[-1]

    def getMin(self) -> int:
        return self.min_pre[-1]
