# Задание 1
# Декораторы выводят ингредиенты в терминал

def bread_print(func):
    def wrapper():
        print("Bread")
        func()
        print("Bread")
    return wrapper


def salat_print(func):
    def wrapper():
        print("Salat")
        func()
    return wrapper


def tomato_print(func):
    def wrapper():
        print("Tomato")
        func()
    return wrapper


def meat_print(func):
    def wrapper():
        print("Meat")
        func()
    return wrapper


@bread_print
@salat_print
@tomato_print
@meat_print
def make_sandwich_print():
    pass


print("Задание 1:")
make_sandwich_print()


print("\nЗадание 2:")
# Декораторы наполняют строку

def bread(func):
    def wrapper():
        return "Bread\n" + func() + "Bread"
    return wrapper


def salat(func):
    def wrapper():
        return "Salat\n" + func()
    return wrapper


def tomato(func):
    def wrapper():
        return "Tomato\n" + func()
    return wrapper


def meat(func):
    def wrapper():
        return "Meat\n" + func()
    return wrapper


@bread
@salat
@tomato
@meat
def make_sandwich():
    return ""


print(make_sandwich())


print("\nЗадание 3:")
# Собственная реализация кеша

def cache(func):
    results = {}

    def wrapper(*args):
        if args in results:
            print("Результат взят из кеша")
            return results[args]

        print("Функция вызвана")
        result = func(*args)
        results[args] = result
        return result

    return wrapper


@cache
def add(a, b):
    return a + b


print(add(2, 3))
print(add(2, 3))
print(add(5, 10))
print(add(5, 10))