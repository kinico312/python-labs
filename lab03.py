# Лабораторная №3. Ввести x и вывести все числа от 1 до x вида 3^K * 5^L * 7^M, где K, L, M >= 0.

def find_numbers(x):
    result = []
    for n in range(1, x + 1):
        remainder = n
        for p in (3, 5, 7):
            while remainder > 1 and remainder % p == 0:
                remainder //= p
        if remainder == 1:
            result.append(n)
    return result


if __name__ == '__main__':
    x = int(input('Введите x: '))
    print('Числа:', *find_numbers(x))
