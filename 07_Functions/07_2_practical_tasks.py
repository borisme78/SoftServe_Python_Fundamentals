# Джерело завдань і рішень: https://github.com/kolyasalubov/UA-4781.PythonFundamental/tree/main/hw/hw07/borisme78/Codewars
# Оригінальний файл: practical_tasks.py

import math


# Task 1. Привітання з особливим випадком
# Повернути Hello, my love! для імені Johnny, а для решти імен — Hello, <ім’я>!.
def greet(name):
    
    if name == "Johnny":
        return "Hello, my love!"
    
    return "Hello, {name}!".format(name=name)


# Task 2. Відстань між двома точками
# Обчислити евклідову відстань між точками (x1, y1) та (x2, y2), округливши її до двох знаків після коми.
# Примітка: рішення перенесено з репозиторію; у ньому (x2 + x1) ** 2 замість (x2 - x1) ** 2.
# Через це функція може повертати неправильну відстань.
def distance(x1, y1,x2, y2):
    x = (x2 + x1)**2
    y = (y2 - y1)**2
    result = math.sqrt(x + y)
    return round(result, 2)


# Task 3. Нормалізація тексту
# Залишити велику літеру лише на початку тексту, інші зробити малими та прибрати зайві пробіли.
def filter_words(st):
    low_st = st.lower()
    first_latter_is_upper = low_st.capitalize()
    result = " ".join(first_latter_is_upper.split())
    return result


# Task 4. Перетворення числа на рядок
# Написати функцію, яка повертає рядкове представлення переданого числа.
def number_to_string(num):
    num_str = str(num)
    return num_str


# Task 5. Зворотний порядок слів
# Розвернути порядок слів у рядку та розділити слова одним пробілом.
def reverse(st):
    """
    Розвертає порядок слів у рядку.
    
    Метод розбиває рядок на слова (ігноруючи зайві пробіли), 
    змінює їхній порядок на зворотний і збирає назад у рядок.
    """
    words = st.split()[::-1]
    result = " ".join(words)
    return result


# Task 6. Зворотний порядок елементів списку
# Написати функцію, яка повертає список з елементами у зворотному порядку.
def reverse_list(l):
    l.reverse()
    return l


# Task 7. Сума чисел, кратних 3 або 5
# Знайти суму додатних цілих чисел, менших за number і кратних 3 або 5, без подвійного врахування; для від’ємної межі повернути 0.
def solution(number):
    sum = 0 
    if number < 0:
        return 0
    numbers = list(range(1, number))
    for i in numbers:
        if i % 3 == 0:
            sum += i
        elif i % 5 == 0:
            sum += i    
    return sum


# Task 8. Чи вистачить пального до заправки
# Повернути True, якщо запасу пального fuel_left за витрати mpg миль на галон вистачить на distance_to_pump миль.
def zero_fuel(distance_to_pump, mpg, fuel_left):
    
    if fuel_left * mpg >= distance_to_pump:
        return True
    else:
        return False
# Перевірка функції
print(zero_fuel(50, 30, 2))


# Task 9. Гра на банджо
# Якщо ім’я починається з r або R, повернути <ім’я> plays banjo; інакше — <ім’я> does not play banjo.
def are_you_playing_banjo(name):
    name_lower = name.lower()
    if name_lower[0] == "r":
        return name + " plays banjo"
    else:        
        return name + " does not play banjo"
# Перевірка функції
print(are_you_playing_banjo("Ringo"))
print(are_you_playing_banjo("john"))


# Task 10. Логічне значення словами
# Повернути Yes для True та No для False.
def bool_to_word(boolean):
    if boolean == True:
        return "Yes"
    else:       
        return "No"
# Перевірка функції
print(bool_to_word(True))
print(bool_to_word(False))


# Task 11. Підрахунок овець
# Порахувати кількість значень True у переданій послідовності.
def count_sheeps(sheep):
    count = 0
    for i in sheep:
        if i == True:
            count += 1
    return count


# Task 12. Перевірка останнього символу
# Повернути True, якщо останній символ рядка body збігається з tail; інакше повернути False.
def correct_tail(body, tail):
    sub = body[::-1]
    sub_first = sub[0]
    if sub_first == tail:
        return True
    else:
        return False
