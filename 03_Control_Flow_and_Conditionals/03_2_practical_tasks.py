# Task 1. Підрахунок кількості цифр числа
# Прибираємо знак мінус, перевіряємо, чи залишилися лише цифри, та рахуємо їхню кількість
number = input("Введіть ціле число: ")
result = 0
number = number.replace("-", "")

if number.isdigit():
    result = str(number)
    lent_nubmer = len(result)
    result = lent_nubmer
else:
    result = "Wrong data type"

print("Результат:", result)


# Task 2. Перетворення оцінки на літерну
# Перевіряємо пороги балів від найбільшого до найменшого та визначаємо літерну оцінку
grade = int(input("Введіть оцінку в балах: "))

if grade > 90:
    result = "A"
elif grade > 80:
    result = "B"
elif grade > 70:
    result = "C"
elif grade > 60:
    result = "D"
elif grade > 50:
    result = "E"
elif grade > 0:
    result = "F"
else:
    result = "Wrong number"

print("Результат:", result)


# Task 3. Сортування трьох чисел за зростанням
# Порівнюємо три числа та виводимо їх від найменшого до найбільшого
num1 = int(input("Введіть перше ціле число: "))
num2 = int(input("Введіть друге ціле число: "))
num3 = int(input("Введіть третє ціле число: "))

if num1 <= num2 <= num3:
    print("Результат:", num1, num2, num3)
elif num1 <= num3 <= num2:
    print("Результат:", num1, num3, num2)
elif num2 <= num1 <= num3:
    print("Результат:", num2, num1, num3)
elif num2 <= num3 <= num1:
    print("Результат:", num2, num3, num1)
elif num3 <= num1 <= num2:
    print("Результат:", num3, num1, num2)
else:
    print("Результат:", num3, num2, num1)


# Task 4. Простий калькулятор
# Виконуємо вибрану арифметичну дію; для невідомого оператора повертаємо Wrong operator
num1 = int(input("Введіть перше ціле число: "))
num2 = int(input("Введіть друге ціле число: "))
operator = input("Введіть дію (+, -, *, /): ")

if operator == "+":
    print("Результат:", num1 + num2)
elif operator == "-":
    print("Результат:", num1 - num2)
elif operator == "*":
    print("Результат:", num1 * num2)
elif operator == "/":
    print("Результат:", num1 / num2)
else:
    print("Результат:", "Wrong operator")
