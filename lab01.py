# Лабораторная №1. Ввести строку из скобок (), [], {}, проверить правильность их расположения.

def check(s):
    stack = []
    pairs = {')': '(', ']': '[', '}': '{'}
    for c in s:
        if c in pairs.values():
            stack.append(c)
        elif c in pairs:
            if not stack or stack.pop() != pairs[c]:
                return False
        else:
            return False
    return not stack


if __name__ == '__main__':
    s = input('Введите строку: ')
    print('Строка существует' if check(s) else 'Строка не существует')
