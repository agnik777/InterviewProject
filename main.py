from stack import Stack


brackets_lib = {'(': ')', '[': ']', '{': '}'}
brackets_stack = Stack()

def balanced_sequences(sequences):
    for bracket in sequences:
        if bracket in brackets_lib:
            brackets_stack.push(brackets_lib[bracket])
        else:
            if bracket == brackets_stack.peek():
                brackets_stack.pop()
            else:
                return f'Последовательность {sequences} - несбалансированная.'
    if brackets_stack.is_empty():
        return f'Последовательность {sequences} - сбалансированная.'
    else:
        return f'Последовательность {sequences} - несбалансированная.'

if __name__ == '__main__':

    sequence = input('Введите последовательность скобок: ')
    print(balanced_sequences(sequence))
