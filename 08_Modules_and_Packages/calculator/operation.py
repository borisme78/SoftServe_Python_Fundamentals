# Джерело: https://github.com/kolyasalubov/UA-4781.PythonFundamental/blob/main/hw/hw08/borisme78/calculator/operation.py

# Допоміжний модуль до Task 1. Арифметичні операції
# Реалізуємо додавання, віднімання, множення та ділення з перевіркою ділення на нуль.

import math
def add (a, b):
    return a + b
def subtract (a, b):
    return a - b
def multiply (a, b):
    return a * b
def divide (a, b):
    if b == 0:
        return "На нуль ділити не можна"
    return a / b
