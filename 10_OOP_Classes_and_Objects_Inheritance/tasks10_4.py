##############################################

# Завдання I. Звичайний і спеціальний м'яч (Ball-super-ball).
# Створити клас Ball з атрибутом ball_type. Якщо тип не передано під час
# створення об'єкта, використовувати значення 'regular'; інакше зберігати переданий тип.
class Ball:
    def __init__(self, ball_type = 'regular'):
        self.ball_type = ball_type
    

ball1 = Ball()
ball2 = Ball('Super')
print(ball1.ball_type)
print(ball2.ball_type)

##############################################

# Завдання II. Колір привида (Color-ghost).
# Створити клас Ghost. Під час створення кожного екземпляра випадково вибирати
# значення атрибута color зі списку: 'white', 'yellow', 'purple', 'red'.
import random 
class Ghost:

    def __init__(self):
        colors = ['white', 'yellow', 'purple', 'red']
        self.color = random.choice(colors)

ghost = Ghost()

print(ghost.color)

##############################################

# Завдання III. Адам і Єва: базовий клас і підкласи (Basic-subclasses-Adam-and-Eve).
# Створити базовий клас Human та дочірні класи Man і Woman.
# Функція God() має створювати Адама й Єву та повертати список із двох об'єктів:
# спочатку екземпляр Man, потім екземпляр Woman.
class Human:
    def __init__(self):
        pass

class Man(Human):
    def __init__(self):
        pass

class Woman(Human):
    def __init__(self):
        pass        

def God():
    adam = Man()
    eve = Woman()
    return[adam, eve]

#############################################

# Завдання IV. Клас людини та її опис (Classy-classes).
# Створити клас Person, що приймає ім'я name та вік age.
# Додати властивість info, яка повертає опис у форматі "{name}s age is {age}".
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    @property
    def info(self):
        
        return f"{self.name}s age is {self.age}"

per1 = Person("John", 34)
print(per1.info)

#############################################

# Завдання V. Побудова сфер (Building Spheres).
# Створити клас Sphere з радіусом radius і масою mass.
# Додати методи отримання радіуса й маси та обчислення об'єму,
# площі поверхні й густини сфери:
# V = (4 / 3) * pi * r**3; S = 4 * pi * r**2; густина = mass / V.
# Результати обчислень округлювати до п'яти знаків після коми.
import math

class Sphere:
    def __init__(self,radius, mass):
        self.radius = radius
        self.mass = mass

    def get_radius(self):
        return self.radius

    def get_mass(self):
        return self.mass

    def get_volume(self):
        result = (4/3) * math.pi * (self.radius ** 3)
        return round(result, 5)

    def get_surface_area(self):
        result = 4 * math.pi * (self.radius ** 2)
        return round(result, 5)

    def get_density(self):
        result = self.mass / self.get_volume()
        return round(result, 5)
    
ball = Sphere(2, 50)

print(ball.get_radius())
print(ball.get_mass())
print(ball.get_volume())
print(ball.get_surface_area())
print(ball.get_density())

#############################################

# Завдання VI. Динамічна зміна класів (Dynamic Classes).
# Написати функцію class_name_changer(cls, new_name), яка змінює ім'я
# переданого класу через __name__ та повертає цей клас.
# Нове ім'я має починатися з великої літери й містити лише літери та цифри.
# Для некоректного імені передбачити виняток ValueError.
def class_name_changer(cls, new_name):
    if not (new_name[0].isupper() and new_name.isalnum()):
        raise ValueError('Invalid class name')
    cls.__name__ = new_name
    return cls


class MyClass:
    pass

class_name_changer(MyClass, 'NewClass')
print(MyClass.__name__)
