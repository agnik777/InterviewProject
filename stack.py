class Stack:

    def __init__(self):
        self.stack = []

    def is_empty(self):
        if not self.stack:
            return True
        else:
            return False

    def push(self, element):
        self.stack.append(element)

    def pop(self):
        try:
            last_element = self.stack[-1]
            self.stack = self.stack[:-1]
            return last_element
        except IndexError:
            return None

    def peek(self):
        try:
            return self.stack[-1]
        except IndexError:
            return None

    def size(self):
        return len(self.stack)
