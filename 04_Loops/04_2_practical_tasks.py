
# Task 1. Перетворення списку цілих чисел на дробові
# Зчитуємо числа через пробіл, перетворюємо кожне на float та виводимо обидва списки
list_int = input("Введіть цілі числа через пробіл: ")
list_int = list_int.replace(",", "").split()
list_int = list(list_int)
list_float = []
for i in list_int:
    if i * 1 == i:
        i = float(i)
        list_float.append(i)

print("Початковий список:", "[" + ", ".join(list_int) + "]")
print("Результат:", list_float)
