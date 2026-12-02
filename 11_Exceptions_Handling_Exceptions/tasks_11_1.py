# Завдання 1. Перевірка віку та визначення парності.
# Написати програму, яка запитує в користувача вік і повідомляє,
# чи введене значення є парним або непарним.
# Якщо введено від'ємний вік, породити виняток та обробити його.
# Основний код програми має викликати функцію, яка обробляє введені дані.
class CustomError(Exception): 
    
    def __init__(self, data): 
      self.data = data
    

def age_even_or__odd(age: int):
    if age % 2 == 0:
        print('Age is even')
    else:
        print('Age is odd')

def negative_age(age):
    if age < 0:
        raise CustomError('Age cannot be negative')

try:
    age = int(input('Enter your age:'))
     
    negative_age(age)

    age_even_or__odd(age)

except ValueError as e :
    print(f'ValueError: {e}')

except CustomError as e:
    print('Error:', e.data)

else:
    print('The program is working properly')

finally:
    print('The program is closed')
##########################################

# Завдання 2. Визначення дня тижня за номером.
# Написати програму, яка зчитує число та виводить відповідний день тижня:
# 1 — понеділок, 2 — вівторок, 3 — середа, 4 — четвер,
# 5 — п'ятниця, 6 — субота, 7 — неділя.
# Передбачити обробку нечислового введення та чисел поза діапазоном 1–7,
# зокрема 8 і більше.

class CustomError(Exception):
    def __init__(self, data):
        self.data = data 

def analyzes_number(number: int ):
    days = {1: 'Monday', 2: 'Tuesday', 3: 'Wednesday', 4: 'Thursday',
            5: 'Friday', 6: 'Saturday', 7: 'Sunday' }
    return days.get(number)

def validate_number(number: int):
    if number < 1 or number > 7:
        raise CustomError('Enter number between 1 and 7')



try:
    number = int(input('Enter number: '))
    validate_number(number)
    name_day = analyzes_number(number)
    print(name_day)

except ValueError as e:
    print(f'ValueError: {e}')

except CustomError as e :
    print('Error:', e.data)
    

else:
    print(f'Have a nice {name_day}')

finally:
    print('The program is closed')