# Лабораторная №15. Ввести бинарное дерево в линейно-скобочной записи и вывести прямой, центральный и концевой рекурсивные обходы.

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


def preorder(node):
    if node is None:
        return []
    return [node.value] + preorder(node.left) + preorder(node.right)


def inorder(node):
    if node is None:
        return []
    return inorder(node.left) + [node.value] + inorder(node.right)


def postorder(node):
    if node is None:
        return []
    return postorder(node.left) + postorder(node.right) + [node.value]


if __name__ == "__main__":
    try:
        root = read_tree(input("Введите дерево: "))
        print("Прямой обход:", *preorder(root))
        print("Центральный обход:", *inorder(root))
        print("Концевой обход:", *postorder(root))
    except ValueError:
        print("Некорректная запись дерева")
