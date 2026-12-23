# Лабораторная №10. Ввести последовательность чисел и отсортировать её слиянием.

def merge_sort(a):
    if len(a) <= 1:
        return a
    middle = len(a) // 2
    left = merge_sort(a[:middle])
    right = merge_sort(a[middle:])

    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    return result + left[i:] + right[j:]


if __name__ == '__main__':
    numbers = list(map(int, input('Введите числа через пробел: ').split()))
    print('Результат:', *merge_sort(numbers))
