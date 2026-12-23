# Лабораторная №8. Ввести последовательность целых чисел и отсортировать её по разрядам.

def sort_positive(a):
    if not a:
        return a
    m = max(a)
    exp = 1
    while exp <= m:
        buckets = [[] for _ in range(10)]
        for x in a:
            digit = (x // exp) % 10
            buckets[digit].append(x)
        a = []
        for b in buckets:
            a.extend(b)
        exp *= 10
    return a


def radix_sort(a):
    negative = [-x for x in a if x < 0]
    positive = [x for x in a if x >= 0]
    negative = sort_positive(negative)
    positive = sort_positive(positive)
    return [-x for x in negative[::-1]] + positive


if __name__ == '__main__':
    a = list(map(int, input('Введите числа через пробел: ').split()))
    print('Результат:', *radix_sort(a))
