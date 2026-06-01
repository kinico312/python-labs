import os
import pickle
from functools import wraps


# Задание 1
# Кеш с сохранением в файл


def cache(filename, key_type="args"):
    def decorator(func):
        current_cache = {}

        if os.path.exists(filename):
            with open(filename, "rb") as file:
                try:
                    file_cache = pickle.load(file)
                    current_cache.update(file_cache)
                except EOFError:
                    pass

        @wraps(func)
        def wrapper(*args, **kwargs):
            if key_type == "args":
                key = args
            elif key_type == "kwargs":
                key = tuple(sorted(kwargs.items()))
            else:
                raise ValueError("key_type должен быть 'args' или 'kwargs'")

            if key in current_cache:
                print("Результат взят из кеша")
                return current_cache[key]

            print("Функция вызвана")
            result = func(*args, **kwargs)
            current_cache[key] = result

            with open(filename, "wb") as file:
                pickle.dump(current_cache, file)

            return result

        return wrapper

    return decorator


@cache("cache_file.pkl", key_type="args")
def add(a, b):
    return a + b


@cache("cache_file_kwargs.pkl", key_type="kwargs")
def multiply(a=1, b=1):
    return a * b


print("Задание 1:")

print(add(2, 3))
print(add(2, 3))

print(multiply(a=4, b=5))
print(multiply(a=4, b=5))



# Задание 2
# Повторный вызов функции


def retry_on_exception(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        while True:
            try:
                return func(*args, **kwargs)

            except ValueError:
                continue

            except OSError:
                print(f"{func.__name__} raise OsError exception.")
                break

    return wrapper


@retry_on_exception
def test_function():
    value = int(input("Введите число: "))

    if value == 1:
        raise ValueError

    if value == 2:
        raise OSError

    return value


print("\nЗадание 2:")
print(test_function())