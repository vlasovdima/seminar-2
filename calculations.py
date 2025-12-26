
import math
from decorators import timer, cache, validate_args

@validate_args
@timer
def linear(x):
    """Линейная функция: y = x"""
    return x

@validate_args
@timer
def quadratic(x):
    """Квадратичная функция: y = x^2"""
    return x ** 2

@validate_args
@timer
def cubic(x):
    """Кубическая функция: y = x^3"""
    return x ** 3

@validate_args
@timer
def sine(x):
    """Синусоида: y = sin(x)"""
    return math.sin(x)

@validate_args
@timer
def cosine(x):
    """Косинус: y = cos(x)"""
    return math.cos(x)

@validate_args
@timer
def exponent(x):
    """Экспонента: y = e^x"""
    return math.exp(x)

@validate_args
@timer
def logarithm(x):
    """Логарифм: y = ln(x), только для x > 0"""
    if x <= 0:
        raise ValueError("Логарифм определен только для x > 0")
    return math.log(x)

# Функция для получения списка всех доступных функций
def get_available_functions():

    functions = {
        "1": ("linear", linear, "y = x"),
        "2": ("quadratic", quadratic, "y = x^2"),
        "3": ("cubic", cubic, "y = x^3"),
        "4": ("sine", sine, "y = sin(x)"),
        "5": ("cosine", cosine, "y = cos(x)"),
        "6": ("exponent", exponent, "y = e^x"),
        "7": ("logarithm", logarithm, "y = ln(x) - только x > 0"),
    }
    return functions