# Лабораторная №13. Прочитать текстовый файл, построить хеш-таблицу с наложением (линейное пробирование) и записать её в файл.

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
    size = 2 * len(words) + 3
    table = [None] * size
    for word in words:
        i = hash_word(word, size)
        while table[i] is not None and table[i][0] != word:
            i = (i + 1) % size
        if table[i] is not None:
            table[i][1] += 1
        else:
            table[i] = [word, 1]
    return table


def save_table(table, filename):
    with open(filename, 'w', encoding='utf-8') as f:
        for i, item in enumerate(table):
            if item is None:
                f.write(f'{i}: -\n')
            else:
                f.write(f'{i}: {item[0]} ({item[1]})\n')


if __name__ == '__main__':
    source = input('Имя текстового файла: ').strip()
    result = input('Имя результирующего файла: ').strip()
    try:
        save_table(make_table(read_words(source)), result)
        print('Хеш-таблица записана в файл', result)
    except (OSError, UnicodeError) as error:
        print('Ошибка:', error)
