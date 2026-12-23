# Лабораторная №11. Ввести последовательность чисел и отсортировать её методом быстрой сортировки.

def quick_sort(a):
    if len(a) <= 1:
        return a
    pivot = a[len(a) // 2]
    left, middle, right = [], [], []
    for x in a:
        if x < pivot:
            left.append(x)
        elif x > pivot:
            right.append(x)
        else:
            middle.append(x)
    return quick_sort(left) + middle + quick_sort(right)


if __name__ == '__main__':
    numbers = list(map(int, input('Введите числа через пробел: ').split()))
    print('Результат:', *quick_sort(numbers))
