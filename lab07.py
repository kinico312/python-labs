# Лабораторная №7. Ввести последовательность чисел и отсортировать её методом Шелла.

def shell_sort(a):
    gap = len(a) // 2
    while gap > 0:
        for i in range(gap, len(a)):
            x = a[i]
            j = i
            while j >= gap:
                if a[j - gap] <= x:
                    break
                a[j] = a[j - gap]
                j -= gap
            a[j] = x
        gap //= 2
    return a


if __name__ == '__main__':
    a = list(map(int, input('Введите числа через пробел: ').split()))
    print('Результат:', *shell_sort(a))
