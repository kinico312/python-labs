# Лабораторная №14. Прочитать текстовый файл, построить хеш-таблицу со списками (цепочки) и записать её в файл.

import re


def read_words(filename):
    try:
        with open(filename, encoding='utf-8-sig') as f:
            text = f.read()
    except UnicodeDecodeError:
        with open(filename, encoding='cp1251') as f:
            text = f.read()
    return re.findall(r'[^\W\d_]+', text.lower())


def hash_word(word, size):
    h = 0
    for letter in word:
        h = (h * 31 + ord(letter)) % size
    return h


def make_table(words):
    size = max(1, len(words) // 2)
    table = [[] for _ in range(size)]
    for word in words:
        bucket = table[hash_word(word, size)]
        for item in bucket:
            if item[0] == word:
                item[1] += 1
                break
        else:
            bucket.append([word, 1])
    return table


def save_table(table, filename):
    with open(filename, 'w', encoding='utf-8') as f:
        for i, bucket in enumerate(table):
            chain = ' -> '.join(f'{word} ({count})' for word, count in bucket)
            f.write(f'{i}: {chain or "-"}\n')


if __name__ == '__main__':
    source = input('Имя текстового файла: ').strip()
    result = input('Имя результирующего файла: ').strip()
    try:
        save_table(make_table(read_words(source)), result)
        print('Хеш-таблица записана в файл', result)
    except (OSError, UnicodeError) as error:
        print('Ошибка:', error)
