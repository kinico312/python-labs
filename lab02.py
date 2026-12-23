# Лабораторная №2. Вычислить арифметическое выражение с +, -, *, / и скобками, заканчивающееся знаком =. Обработать ошибки.

def calculate(s):
    parts = s.strip()
    if not parts.endswith('='):
        raise ValueError('В конце должен быть знак =')
    s = parts[:-1]
    i = 0
    def peek():
        nonlocal i
        while i < len(s) and s[i].isspace():
            i += 1
        if i < len(s):
            return s[i]
        return ''
    def number():
        nonlocal i
        c = peek()
        if c in ('+', '-'):
            i += 1
            return number() if c == '+' else -number()
        if c == '(':
            i += 1
            value = expression()
            if peek() != ')':
                raise ValueError('Нет закрывающей скобки')
            i += 1
            return value
        start = i
        while i < len(s) and (s[i].isdigit() or s[i] == '.'):
            i += 1
        if start == i:
            raise ValueError('Ожидалось число')
        return float(s[start:i])

    def term():
        nonlocal i
        value = number()
        while peek() in ('*', '/'):
            op = peek()
            i += 1
            right = number()
            if op == '*':
                value *= right
            else:
                value /= right
        return value
    def expression():
        nonlocal i
        value = term()
        while peek() in ('+', '-'):
            op = peek()
            i += 1
            right = term()
            if op == '+':
                value += right
            else:
                value -= right
        return value
    result = expression()
    if peek() != '':
        raise ValueError('Неверное выражение')
    return result


if __name__ == '__main__':
    s = input('Введите выражение с = в конце: ')
    try:
        print('Результат:', calculate(s))
    except ZeroDivisionError:
        print('Ошибка: деление на ноль')
    except ValueError as error:
        print('Ошибка: неверное выражение.', error)
