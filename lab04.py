# Лабораторная №4. Ввести последовательность чисел и отсортировать её методом прочесывания.

def comb_sort(a):
    gap = len(a)
    swapped = True
    while gap > 1 or swapped:
        gap = max(1, gap * 10 // 13)
        swapped = False
        for j in range(gap, len(a)):
            i = j - gap
            if a[i] > a[j]:
                a[i], a[j] = a[j], a[i]
                swapped = True
    return a


if __name__ == '__main__':
    a = list(map(int, input('Введите числа через пробел: ').split()))
    print('Результат:', *comb_sort(a))
