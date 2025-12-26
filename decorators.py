import time
from functools import wraps


# Декоратор для замера времени выполнения
def timer(func):
    """Замеряет время выполнения функции"""

    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"Функция '{func.__name__}' выполнилась за {end - start:.4f} секунд")
        return result

    return wrapper


# Декоратор для кэширования результатов
def cache(func):
    """Кэширует результаты функции"""
    cache_dict = {}

    @wraps(func)
    def wrapper(*args):
        if args in cache_dict:
            print(f"Используем кэш для {args}")
            return cache_dict[args]
        result = func(*args)
        cache_dict[args] = result
        return result

    return wrapper


# Декоратор для проверки аргументов
def validate_args(func):
    """Проверяет, что аргументы - числа"""

    @wraps(func)
    def wrapper(*args, **kwargs):
        for arg in args:
            if not isinstance(arg, (int, float)):
                raise ValueError(f"Аргумент {arg} должен быть числом")
        return func(*args, **kwargs)

    return wrapper


# Декоратор для логирования
def logger(func):
    """Логирует вызовы функции"""

    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Вызываем функцию: {func.__name__}")
        print(f"Аргументы: {args}")
        result = func(*args, **kwargs)
        print(f"Результат: {result}")
        return result

    return wrapper