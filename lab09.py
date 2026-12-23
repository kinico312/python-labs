# Лабораторная №9. Ввести последовательность чисел и отсортировать её пирамидальным методом.

def sift_down(a, root, size):
    while 2 * root + 1 < size:
        child = 2 * root + 1
        if child + 1 < size and a[child + 1] > a[child]:
            child += 1
        if a[root] >= a[child]:
            break
        a[root], a[child] = a[child], a[root]
        root = child


def heap_sort(a):
    size = len(a)
    for root in range(size // 2 - 1, -1, -1):
        sift_down(a, root, size)
    while size > 1:
        size -= 1
        a[0], a[size] = a[size], a[0]
        sift_down(a, 0, size)
    return a


if __name__ == '__main__':
    numbers = list(map(int, input('Введите числа через пробел: ').split()))
    print('Результат:', *heap_sort(numbers))
