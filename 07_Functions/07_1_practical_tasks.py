# Джерело завдань і рішень: https://github.com/kolyasalubov/UA-4781.PythonFundamental/tree/main/hw/hw07/borisme78
# Оригінальні файли: 1.py, 2.py, 3.py

import math


# Task 1. Найбільше з двох чисел
# Написати функцію, яка повертає більше з двох чисел, і додати до неї docstring.
def largest_number(num1, num2):
    """
    This function takes two numbers as input and returns the largest of the two numbers.
    """
    if num1 > num2:
        return num1
    else:
        return num2
# Перевірка функції
if __name__ == "__main__":
    print(largest_number.__doc__)
    print("Largest number is:", largest_number(1, 2))


# Task 2. Обчислення площі фігури
# Написати окремі функції для площі прямокутника, трикутника й кола та викликати потрібну за вибором користувача.

def area_rectangle(length, width):
    """
    This function calculates the area of a rectangle given its length and width.
    """
    return length * width

def area_triangle(base, height):
    """
    This function calculate the area of triangle given its base and height.
    """
    return 0.5 * base * height

def area_circle(radius):
    """
    This function calculates the area of a circle given its radius.
    """
    return math.pi * radius ** 2

def main():
    """
    This function calculates the area based on the user's selection
    Choice1: area of a rectangle
    Choice2: area of a triangle
    Choice3: area of a circle
    """
    
    print("Calculating area:\n1.Rectangle\n2.Triangle\n3.Circle")
    choice = input("Enter your choice (1, 2, or 3): ")
    if choice == "1":
        length = float(input("Enter the length of the rectangle: "))
        width = float(input("Enter the width of the rectangle: "))
        print("Area of the rectangle is:", area_rectangle(length, width))
    elif choice == "2":
        base = float(input("Enter the base of the triangle: "))
        height = float(input("Enter the height of the triangle: "))
        print("Area of the triangle is:", area_triangle(base, height))
    elif choice == "3":
        radius = float(input("Enter the radius of the circle: "))
        print("Area of the circle is:", area_circle(radius))
    else:
        print("Invalid choice. Please select 1, 2, or 3.")
# Перевірка функції
if __name__ == "__main__":
    main()


# Task 3. Підрахунок символів у рядку
# Написати функцію, яка повертає словник із кількістю появ кожного символу; hello → {"h": 1, "e": 1, "l": 2, "o": 1}.
def count_characters(input_string):
    """
    This function takes a string as input and returns a dictionary with the count of each character in the string.
    """
    char_count = {}
    for char in input_string:
        char_count.setdefault(char, 0)
        if char in char_count:
            char_count[char] += 1
    
    return char_count
# Перевірка функції
if __name__ == "__main__":
    print(count_characters('hello'))
