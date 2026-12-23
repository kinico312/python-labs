# Лабораторная №12. Прочитать числа из файла, выполнить внешнюю многофазную сортировку и записать результат в файл.

from tempfile import TemporaryDirectory
from pathlib import Path


RUN_SIZE = 100


def numbers_from_file(f):
    tail = ''
    while True:
        chunk = f.read(8192)
        if not chunk:
            break
        data = tail + chunk
        parts = data.split()
        if not data[-1].isspace() and parts:
            tail = parts.pop()
        else:
            tail = ''
        for item in parts:
            yield int(item)
    if tail:
        yield int(tail)


def write_run(f, values):
    f.writelines(str(value) + '\n' for value in values)
    f.write('\n')


def read_run(f):
    for line in f:
        if not line.strip():
            break
        yield int(line)


def merge_runs(a, b):
    x, y = next(a, None), next(b, None)
    while x is not None and y is not None:
        if x <= y:
            yield x
            x = next(a, None)
        else:
            yield y
            y = next(b, None)
    if x is not None:
        yield x
        yield from a
    if y is not None:
        yield y
        yield from b


def polyphase_sort(input_name, output_name):
    with TemporaryDirectory() as folder:
        with open(Path(folder) / 'runs.txt', 'w+', encoding='utf-8') as runs:
            count = 0
            block = []
            with open(input_name, encoding='utf-8-sig') as source:
                for number in numbers_from_file(source):
                    block.append(number)
                    if len(block) == RUN_SIZE:
                        write_run(runs, sorted(block))
                        count += 1
                        block = []
                if block:
                    write_run(runs, sorted(block))
                    count += 1
            if count == 0:
                Path(output_name).write_text('', encoding='utf-8')
                return

            a, b = 1, 0
            while a + b < count:
                a, b = a + b, a
            counts = [a, b, 0]
            dummy = a + b - count
            runs.seek(0)
            with open(Path(folder) / 'a.txt', 'w+') as f0, \
                 open(Path(folder) / 'b.txt', 'w+') as f1, \
                 open(Path(folder) / 'c.txt', 'w+') as f2:
                tapes = [f0, f1, f2]
                for i in range(2):
                    for _ in range(counts[i]):
                        if dummy:
                            write_run(tapes[i], [])
                            dummy -= 1
                        else:
                            write_run(tapes[i], read_run(runs))
                    tapes[i].seek(0)

                while sum(counts) > 1:
                    out = counts.index(0)
                    first, second = [i for i in range(3) if i != out]
                    pairs = min(counts[first], counts[second])
                    tapes[out].seek(0)
                    tapes[out].truncate()
                    for _ in range(pairs):
                        merged = merge_runs(read_run(tapes[first]), read_run(tapes[second]))
                        write_run(tapes[out], merged)
                    counts[first] -= pairs
                    counts[second] -= pairs
                    counts[out] = pairs
                    tapes[out].seek(0)
                final = counts.index(1)
                with open(output_name, 'w', encoding='utf-8') as result:
                    separator = ''
                    for number in read_run(tapes[final]):
                        result.write(separator + str(number))
                        separator = ' '
                    result.write('\n')


if __name__ == '__main__':
    source = input('Имя входного файла: ').strip()
    result = input('Имя выходного файла: ').strip()
    try:
        polyphase_sort(source, result)
        print('Отсортированные числа записаны в файл', result)
    except (OSError, ValueError) as error:
        print('Ошибка:', error)
