# Лабораторная №6. Ввести последовательность чисел и отсортировать её методом выбора.

def selection_sort(a):
    for i in range(len(a) - 1):
        pos = i
        for j in range(i + 1, len(a)):
            if a[j] < a[pos]:
                pos = j
        if pos != i:
            a[i], a[pos] = a[pos], a[i]
    return a


if __name__ == '__main__':
    a = list(map(int, input('Введите числа через пробел: ').split()))
    print('Результат:', *selection_sort(a))
