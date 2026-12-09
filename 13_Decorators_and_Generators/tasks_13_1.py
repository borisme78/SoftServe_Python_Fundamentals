# 13.1 Practical tasks / CodeRunner [Topic 13]


# Завдання 1. Декоратор, що додає тег до рядка.
# Створити декоратор, який додає "тег" до рядка.
# Тег передається як аргумент декоратора.
def add_tag(tag):
    def decorator(func):
        def wrapper():
            return f'{tag}{func()}{tag}'
        return wrapper

    return decorator


@add_tag("<strong>")
def get_message():
    return "Hello, World!"


print(get_message())
##########################################


# Завдання 2. Генератор усіх комбінацій двох списків.
# Написати функцію-генератор, яка повертає всі комбінації елементів двох списків.
def combinations(list1, list2):
    for item1 in list1:
        for item2 in list2:
            yield (item1, item2)


list1 = [1, 2, 3]
list2 = ['a', 'b', 'c']
for combination in combinations(list1, list2):
    print(combination)
##########################################


# Завдання 3. Цельсій у Фаренгейт за допомогою map.
# Написати функцію celsius_to_fahrenheit(temps), що використовує функцію map.
# Вхідний параметр - список температур у градусах Цельсія.
# Функція повертає новий список температур у градусах Фаренгейта.
# Підказка: F = (C * 9/5) + 32
def celsius_to_fahrenheit(temps):
    result = list(map(lambda x: round(x * (9/5) + 32, 1), temps))
    return result


celsius_temperatures = [0, 10, 20, 30, 40]
print(celsius_to_fahrenheit(celsius_temperatures))
##########################################


# Завдання 4. Генератор чисел Фібоначчі.
# Написати функцію fibonacci_numbers, яка повертає генератор,
# що видає послідовність чисел Фібоначчі.
def fibonacci_numbers():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


fib = fibonacci_numbers()
for i in range(10):
    print(next(fib))
##########################################


# Завдання 5. Цельсій у Фаренгейт за допомогою list comprehension.
# Написати функцію celsius_to_fahrenheit(temps) з використанням list comprehension.
# Вхідний параметр - список температур у градусах Цельсія.
# Функція повертає новий список температур у градусах Фаренгейта.
# Підказка: F = (C * 9/5) + 32
def celsius_to_fahrenheit(temps):
    result = [round(x * (9/5) + 32, 1) for x in temps]
    return result


celsius_temperatures = [-40, -30, -20, -10, 0]
print(celsius_to_fahrenheit(celsius_temperatures))
##########################################
