# Лабораторная №17. Ввести бинарное дерево поиска в скобочной записи. Реализовать меню поиска, добавления и удаления; при выходе вывести дерево.

import re


class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def read_tree(text):
    tokens = re.findall(r"-?\d+|[(),]", text)
    if "".join(tokens) != "".join(text.split()):
        raise ValueError("Недопустимый символ")
    i = 0
    def expect(symbol):
        nonlocal i
        if i == len(tokens) or tokens[i] != symbol:
            raise ValueError("Ошибка записи дерева")
        i += 1
    def parse():
        nonlocal i
        if i == len(tokens) or tokens[i] in (",", ")"):
            return None
        node = Node(int(tokens[i]))
        i += 1

        if i < len(tokens) and tokens[i] == "(":
            expect("(")
            node.left = parse()
            expect(",")
            node.right = parse()
            expect(")")
        return node
    root = parse()
    if i != len(tokens):
        raise ValueError("Лишние символы")
    return root


def search(node, value):
    while node is not None:
        if value == node.value:
            return True
        node = node.left if value < node.value else node.right
    return False


def insert(node, value):
    if node is None:
        return Node(value)
    if value < node.value:
        node.left = insert(node.left, value)
    elif value > node.value:
        node.right = insert(node.right, value)
    return node


def delete(node, value):
    if node is None:
        return None
    if value < node.value:
        node.left = delete(node.left, value)
    elif value > node.value:
        node.right = delete(node.right, value)
    else:
        if node.left is None:
            return node.right
        if node.right is None:
            return node.left

        successor = node.right
        while successor.left is not None:
            successor = successor.left
        node.value = successor.value
        node.right = delete(node.right, successor.value)
    return node


def is_bst(node, low=None, high=None):
    if node is None:
        return True
    if low is not None and node.value <= low:
        return False
    if high is not None and node.value >= high:
        return False
    return is_bst(node.left, low, node.value) and is_bst(node.right, node.value, high)


def tree_string(node):
    if node is None:
        return ""
    if node.left is None and node.right is None:
        return str(node.value)
    return f"{node.value}({tree_string(node.left)},{tree_string(node.right)})"


def main():
    try:
        root = read_tree(input("Введите дерево поиска: "))
        if not is_bst(root):
            print("Это не дерево поиска")
            return
    except ValueError:
        print("Некорректная запись дерева")
        return
    while True:
        print("\n1. Поиск\n2. Добавление\n3. Удаление\n0. Выход")
        choice = input("Введите номер операции: ")
        if choice == "0":
            print("Итоговое дерево:", tree_string(root) or "пустое")
            break
        if choice not in ("1", "2", "3"):
            print("Нет такой операции")
            continue
        try:
            value = int(input("Введите число: "))
        except ValueError:
            print("Нужно целое число")
            continue
        exists = search(root, value)
        if choice == "1":
            print("Элемент найден" if exists else "Элемент не найден")
        elif choice == "2":
            if exists:
                print("Элемент уже есть")
            else:
                root = insert(root, value)
                print("Элемент добавлен")
        elif choice == "3":
            if exists:
                root = delete(root, value)
                print("Элемент удален")
            else:
                print("Элемент не найден")


if __name__ == "__main__":
    main()
