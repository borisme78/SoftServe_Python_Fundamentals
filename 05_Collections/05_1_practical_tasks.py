from typing import List


# Task 1. Вибір невід’ємних цілих чисел зі списку
# Зчитуємо рядок елементів через кому та відбираємо лише цілі числа >= 0
lst = input("Введіть елементи списку через кому: ")
lst_list = list(lst.split(","))
new_lst = []

for i in lst_list:
    i = i.strip()
    if i.isdigit():
        new_lst.append(int(i))
result = new_lst

print("Результат:", result)


# Task 2. Елемент на n-й позиції відсортованого списку
# Перетворюємо рядок на відсортований список чисел і беремо n-й елемент (1-based) або None
lst = input("Введіть цілі числа через кому: ")
n = int(input("Введіть номер позиції n (починаючи з 1): "))

number_list: List[str] = lst.split(",")

number_int: List[int] = list(map(int, number_list))
number_sorted: List[int] = sorted(number_int)

if n > len(number_sorted):
    result = None
else:
    result = number_sorted[n - 1]

print("Результат:", result)


# Task 3. Відсоток чисел, більших або рівних n
# Рахуємо частку чисел >= n у відсотках, заокруглену до одного знака після коми
number = input("Введіть цілі числа через кому: ")
n = int(input("Введіть число n для порівняння: "))
number_list: List[str] = number.split(",")

number_int: List[int] = list(map(int, number_list))
number_sorted: List[int] = sorted(number_int)

# selecting a number from the list that is greater than or equal to num — вибрати зі списку число, яке більше або дорівнює num
element_greater_or_equal: List[int] = []
for i in number_sorted:
    if i >= n:
        element_greater_or_equal.append(i)

len_number_sorted: int = len(number_sorted)

len_element_greater_or_equal: int = len(element_greater_or_equal)

result = round((100 / len_number_sorted * len_element_greater_or_equal), 1)

print("Результат:", result, "%")


# Task 4. Додавання індексу до кожного елемента списку
# Додаємо до кожного числа його індекс у списку (0, 1, 2, ...)
lst: str = input("Введіть цілі числа через кому: ")
lst_split: list = lst.split(",")
list_int_number: list = list(map(int, lst_split))
result: list = []
for i, val in enumerate(list_int_number):
    result.append(i + val)

print("Результат:", result)


# Task 5. Унікальні числа, які зустрічаються непарну кількість разів
# Відбираємо числа з непарною частотою появи без повторів у результаті
lst: str = input("Введіть цілі числа через кому: ")
lst_split: List[str] = lst.split(",")
list_int_number: List[int] = list(map(int, lst_split))
result: List[int] = []

for num in list_int_number:
    if list_int_number.count(num) % 2 != 0 and num not in result:
        result.append(num)

print("Результат:", result)