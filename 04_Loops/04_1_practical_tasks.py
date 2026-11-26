import math


# Task 1. Перетворення десяткового числа на двійкове
# Послідовно ділимо число на 2 та записуємо остачі у зворотному порядку
decimal = int(input("Введіть невід’ємне ціле число: "))

bainery_num = ""
if decimal == 0:
    print("Результат:", decimal)
else:
    while decimal > 0:
        remaind = decimal % 2
        bainery_num = str(remaind) + bainery_num
        decimal = decimal // 2
    print("Результат:", bainery_num)


# Task 2. Середнє арифметичне цифр з округленням угору
# Додаємо цифри числа, ділимо суму на їхню кількість і округлюємо результат угору
n = int(input("Введіть невід’ємне ціле число: "))

suma_digit = 0
result = 0
string_n = str(n)
lenght = len(string_n)

for i in string_n:
    digit = int(i)
    suma_digit += digit

result = math.ceil(suma_digit / lenght)

print("Результат:", result)


# Task 3. Підрахунок голосних літер
# Перебираємо текст і рахуємо малі англійські голосні a, e, i, o та u
word = input("Введіть текст малими англійськими літерами: ")

count = 0

for i in word:
    if i == "a":
        count = count + 1
    elif i == "e":
        count = count + 1
    elif i == "i":
        count = count + 1
    elif i == "o":
        count = count + 1
    elif i == "u":
        count = count + 1

print("Результат:", count)


# Task 4. Перетворення двійкових цифр на логічні значення
# Замінюємо кожну цифру 1 на True, а кожну цифру 0 — на False та формуємо список
binary_number = input("Введіть двійкове число (лише 0 та 1): ")

list_true_false = []

for i in binary_number:
    if i == "1":
        list_true_false.append(True)
    elif i == "0":
        list_true_false.append(False)

print("Результат:", list_true_false)


# Task 5. Перевірка повторень символів
# Без урахування регістру перевіряємо, чи є символ, який зустрічається рівно двічі
word = input("Введіть слово для перевірки повторень: ")
word = word.lower()
result = True
for i in word:
    if word.count(i) == 2:
        result = False

print("Результат:", result)
