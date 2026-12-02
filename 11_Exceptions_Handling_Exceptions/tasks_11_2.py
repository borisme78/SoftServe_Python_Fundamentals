import re


# Завдання 1. Ділення двох чисел з обробкою винятків.
# Написати функцію divide(numerator, denominator), яка приймає чисельник
# і знаменник та використовує конструкцію try/except.
# Для коректних числових аргументів повернути рядок "Result is {частка}".
# При діленні на нуль повернути повідомлення:
# "Oops, {чисельник}/{знаменник}, division by zero is error!!!".
# Якщо аргументи не є числами, повернути повідомлення:
# "Value Error! You did not enter a number!".
# Числові рядки, наприклад "9", не перетворювати на числа.


def divide(numerator, denominator):
    try:
        return f"Result is {numerator / denominator}"
    except ZeroDivisionError:
        return f"Oops, {numerator}/{denominator}, division by zero is error!!!"
    except (TypeError, ValueError):
        return "Value Error! You did not enter a number!"


# Завдання 2. Перевірка парності з обробкою некоректного введення.
# Написати функцію check_odd_even(number), яка використовує try/except
# та повертає одне з повідомлень:
# "Entered number is even" — для парного числа;
# "Entered number is odd" — для непарного числа;
# "You entered not a number." — якщо значення неможливо перетворити на ціле число.


def even_or_odd(number: int) -> str:
    if number % 2 == 0:
        return "Entered number is even"
    return "Entered number is odd"


def check_odd_even(number):
    try:
        return even_or_odd(int(number))
    except (TypeError, ValueError, OverflowError):
        return "You entered not a number."


# Завдання 3. Власний виняток для перевірки тексту.
# Створити клас InputError з атрибутом data та функцію check_text(text).
# Якщо аргумент не є рядком, породити InputError з data = "Type text error".
# Якщо довжина рядка менша за 3, використати повідомлення "Short text error".
# Якщо довжина рядка більша за 15, використати повідомлення "Long text error".
# Для рядка довжиною від 3 до 15 включно повернути True.
# Функція test_input(text) має виводити результат або атрибут data винятку.


class InputError(Exception):
    def __init__(self, data):
        super().__init__(data)
        self.data = data


def check_text(text):
    if not isinstance(text, str):
        raise InputError("Type text error")
    if len(text) < 3:
        raise InputError("Short text error")
    if len(text) > 15:
        raise InputError("Long text error")
    return True


def test_input(text):
    try:
        print(check_text(text))
    except InputError as error:
        print(error.data)


# Завдання 4. Перевірка додатності числа з власним винятком.
# Створити клас MyError і функцію check_positive(number), яка перетворює
# аргумент на float та використовує try/except.
# Для додатного числа повернути "You input positive number: {число}".
# Для від'ємного числа або нуля породити MyError із повідомленням
# "You input negative number: {число}. Try again.", перехопити й повернути
# саме об'єкт винятку, щоб isinstance(result, MyError) повертав True.
# Для некоректного введення повернути рядок "Error type: ValueError!".


class MyError(Exception):
    def __init__(self, data):
        super().__init__(data)
        self.data = data


def check_positive(number):
    try:
        number = float(number)
        if number <= 0:
            raise MyError(f"You input negative number: {number}. Try again.")
        return f"You input positive number: {number}"
    except MyError as error:
        return error
    except (TypeError, ValueError):
        return "Error type: ValueError!"


# Завдання 5. Перевірка логіна працівника.
# Написати функцію check_login(login), яка перевіряє роль та ідентифікатор у логіні.
# Допустимі ролі: admin та employee; ідентифікатор — натуральне число від 1.
# Роль та ідентифікатор можуть розділятися символами "-", "-id" або "id".
# Перевірка має бути нечутливою до регістру.
# Для коректного логіна повернути True, інакше породити ValueError
# з повідомленням "incorrect login '{логін}'".



def check_login(login: str) -> bool:
    if not isinstance(login, str):
        raise ValueError(f"incorrect login '{login}'")

    match = re.fullmatch(r"(admin|employee)(-id|-|id)(\d+)", login.strip(), re.IGNORECASE)
    if match is None or int(match.group(3)) < 1:
        raise ValueError(f"incorrect login '{login}'")
    return True


# Завдання 6. Повторне введення віку до отримання коректного значення.
# Зчитувати вік через input(); вік має бути натуральним числом, більшим за 0.
# Якщо введено некоректне значення, повторити запит.
# Коли введено коректний вік, вивести його та завершити цикл.
# У розв'язанні не використовувати if; перевірку виконувати наданою функцією
# check_age(age), яка породжує ValueError для недодатного віку.


# Надана функція перевірки з умови завдання.
def check_age(age):
    if age <= 0:
        raise ValueError("Incorrect age")

def read_age():
    while True:
        try:
            age = int(input())
            check_age(age)
            print(age)
            break
        except ValueError:
            pass


if __name__ == "__main__":
    # Приклади до завдання 1.
    print(divide(4, 8))
    print(divide(-1, 4))
    print(divide(8, 0))
    print(divide(-8, -2))
    print(divide("9", 3))
    print(divide("avr", 5))

    # Приклади до завдання 2.
    print(check_odd_even(15))
    print(check_odd_even(-6))
    print(check_odd_even(0))
    print(check_odd_even("plp"))
    print(check_odd_even(36))

    # Приклади до завдання 3.
    test_input("")
    test_input("Hello world")
    test_input("Long text that can not be placed in some document")
    test_input({})

    # Приклади до завдання 4.
    print(check_positive(8.9))
    print(check_positive(-19))
    print(check_positive(0.7))
    print(check_positive(-0.6))
    print(check_positive("abs"))
    print(check_positive("45"))
    print(isinstance(check_positive("-235"), MyError))

    # Приклади до завдання 5.
    print(check_login("employee-124"))

    try:
        print(check_login("incorrect_login"))
    except ValueError:
        print("Catched")

    for login in (
        "ADMIN-ID124",
        "admin-iD3457",
        "AdMinid2",
        "ADmin-569",
        "employee-124",
        "emPloyee-124",
        "EMPLOYEE-4689",
        "EMPLOYEE-4689",
    ):
        print(check_login(login))

    # Приклади до завдання 6.
    read_age()
