from pathlib import Path


# Task 1. Операції з чотирицифровим числом
# Знаходимо добуток цифр, записуємо число у зворотному порядку та сортуємо його цифри
number = int(input("Введіть додатне чотирицифрове число: "))

product = list(str(number))

product = int(product[0]) * int(product[1]) * int(product[2]) * int(product[3])

print("Добуток цифр:", product)

reversed_number = str(number)[::-1]

print("Число у зворотному порядку:", reversed_number)

sorted_number = sorted(str(number))
sorted_number = int("".join(sorted_number))

print("Цифри за зростанням:", sorted_number)


# Task 2. Філософія Python
# Рахуємо входження better, never та is, переводимо текст у верхній регістр і замінюємо i на &
python_philosophy = Path(__file__).with_name("python_philosophy.txt").read_text(encoding="utf-8")

better_count = python_philosophy.count("better")

print("Кількість слова 'better':", better_count)

never_count = python_philosophy.count("never")

print("Кількість слова 'never':", never_count)

is_count = python_philosophy.count("is")

print("Кількість 'is':", is_count)

zen_upper = python_philosophy.upper()

print("Текст великими літерами:")
print(zen_upper)

zen_replace = python_philosophy.replace("i", "&")

print("Текст із заміною 'i' на '&':")
print(zen_replace)


# Task 3. Обмін значень змінних
# Міняємо значення a та b місцями за допомогою одночасного присвоєння
a = int(input("Введіть значення a: "))
b = int(input("Введіть значення b: "))
a, b = b, a

print("Після обміну: a =", a, "b =", b)
