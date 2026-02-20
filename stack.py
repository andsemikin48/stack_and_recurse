class Stack:
    """Класс реализующий стек"""
    def __init__(self):
        self.items = []

    def is_empty(self):
        return len(self.items) == 0

    def push(self, item):
        self.items.append(item)

    def pop(self):
        return self.items.pop() if not self.is_empty() else None

    def peek(self):
        return self.items[-1] if not self.is_empty() else None

    def size(self):
        return len(self.items) if not self.is_empty() else None

stack = Stack()
print(stack.is_empty())
print(stack.size())
stack.push([1, 2, 3])
stack.push([5, 6, 7])
stack.push([8, 9, 0])
print(stack.is_empty())
print(stack.size())
print(stack.pop())
print(stack.size())
print(stack.peek())
print(stack.size())
print(stack.pop())
print(stack.pop())
print(stack.size())
print(stack.peek())
print(stack.is_empty())