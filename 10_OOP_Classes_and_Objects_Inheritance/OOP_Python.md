# Об'єктно-орієнтоване програмування (ООП) у Python

Повний конспект: базові поняття, чотири принципи ООП, особливості Python, магічні методи, принципи SOLID та корисні практики.

---

## Зміст

1. [Що таке ООП](#1-що-таке-ооп)
2. [Клас і об'єкт](#2-клас-і-обєкт)
3. [Конструктор `__init__` і `self`](#3-конструктор-__init__-і-self)
4. [Атрибути: екземпляра і класу](#4-атрибути-екземпляра-і-класу)
5. [Методи: звичайні, класові, статичні](#5-методи-звичайні-класові-статичні)
6. [Принцип 1 — Інкапсуляція](#6-принцип-1--інкапсуляція)
7. [Принцип 2 — Наслідування](#7-принцип-2--наслідування)
8. [Принцип 3 — Поліморфізм](#8-принцип-3--поліморфізм)
9. [Принцип 4 — Абстракція](#9-принцип-4--абстракція)
10. [Магічні (dunder) методи](#10-магічні-dunder-методи)
11. [Композиція та агрегація](#11-композиція-та-агрегація)
12. [Dataclasses](#12-dataclasses)
13. [`__slots__`](#13-__slots__)
14. [Протоколи та duck typing](#14-протоколи-та-duck-typing)
15. [Метакласи (коротко)](#15-метакласи-коротко)
16. [Принципи SOLID](#16-принципи-solid)
17. [Інші принципи: DRY, KISS, YAGNI](#17-інші-принципи-dry-kiss-yagni)
18. [Поширені помилки](#18-поширені-помилки)
19. [Шпаргалка](#19-шпаргалка)

---

## 1. Що таке ООП

**Об'єктно-орієнтоване програмування** — це підхід (парадигма), у якому програма будується з **об'єктів**, що поєднують у собі:

- **дані** (стан, атрибути) — *що об'єкт знає*;
- **поведінку** (методи) — *що об'єкт уміє робити*.

Альтернативи: процедурне програмування (функції + дані окремо) та функціональне (чисті функції, незмінні дані). Python — **мультипарадигмова** мова: можна писати в будь-якому стилі, але **все в Python є об'єктом** — числа, рядки, функції, модулі і навіть самі класи.

```python
print(type(5))          # <class 'int'>
print(type("hi"))       # <class 'str'>
print(type(len))        # <class 'builtin_function_or_method'>
print(isinstance(5, object))  # True
```

**Навіщо ООП:**
- моделювати предметну область природно (Користувач, Замовлення, Рахунок);
- повторно використовувати код (наслідування, композиція);
- приховувати складність (інкапсуляція, абстракція);
- легко розширювати систему (поліморфізм).

---

## 2. Клас і об'єкт

- **Клас** — це шаблон (креслення), що описує, які дані й методи матимуть об'єкти.
- **Об'єкт (екземпляр)** — конкретна «річ», створена за цим шаблоном.

Аналогія: клас — креслення будинку, об'єкт — конкретний збудований будинок.

```python
class Dog:
    pass

rex = Dog()      # створення екземпляра
barbos = Dog()

print(rex is barbos)        # False — це різні об'єкти
print(isinstance(rex, Dog)) # True
```

Назви класів пишуть у стилі **PascalCase** (`BankAccount`, `HttpClient`) — це вимога PEP 8.

---

## 3. Конструктор `__init__` і `self`

`__init__` — метод **ініціалізації**, який викликається автоматично після створення об'єкта. У ньому задають початковий стан.

`self` — посилання на **поточний екземпляр**. Python передає його першим аргументом автоматично. Назва `self` — це домовленість, а не ключове слово, але її варто завжди дотримуватися.

```python
class Dog:
    def __init__(self, name, age):
        self.name = name   # атрибут екземпляра
        self.age = age

    def bark(self):
        return f"{self.name} каже: Гав!"

rex = Dog("Рекс", 3)
print(rex.bark())        # Рекс каже: Гав!
# Насправді це те саме, що:
print(Dog.bark(rex))     # Рекс каже: Гав!
```

> **Тонкість:** справжній «конструктор» — це `__new__` (він створює об'єкт), а `__init__` лише ініціалізує вже створений. `__new__` перевизначають рідко — для незмінних типів (наслідування від `int`, `str`, `tuple`) або для патерну Singleton.

```python
class Singleton:
    _instance = None
    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

print(Singleton() is Singleton())  # True
```

---

## 4. Атрибути: екземпляра і класу

| Вид | Де визначається | Чий |
|---|---|---|
| Атрибут **екземпляра** | `self.x = ...` всередині методів | свій у кожного об'єкта |
| Атрибут **класу** | у тілі класу | спільний для всіх екземплярів |

```python
class Dog:
    species = "Canis familiaris"   # атрибут класу
    count = 0

    def __init__(self, name):
        self.name = name           # атрибут екземпляра
        Dog.count += 1

a = Dog("Рекс")
b = Dog("Бім")
print(a.species, b.species)  # однаково
print(Dog.count)             # 2
```

**Порядок пошуку атрибута:** спочатку `obj.__dict__` (екземпляр) → потім клас → потім батьківські класи (за MRO).

### ⚠️ Пастка зі змінюваними атрибутами класу

```python
class Bad:
    items = []          # один список на ВСІ екземпляри!
    def add(self, x):
        self.items.append(x)

a, b = Bad(), Bad()
a.add(1)
print(b.items)  # [1]  — несподівано!

class Good:
    def __init__(self):
        self.items = []  # окремий список для кожного
```

---

## 5. Методи: звичайні, класові, статичні

```python
class Pizza:
    def __init__(self, ingredients):
        self.ingredients = ingredients

    # 1. Метод екземпляра — працює з конкретним об'єктом (self)
    def describe(self):
        return f"Піца з: {', '.join(self.ingredients)}"

    # 2. Метод класу — отримує сам клас (cls); часто — альтернативний конструктор
    @classmethod
    def margherita(cls):
        return cls(["моцарела", "томати"])

    # 3. Статичний метод — не отримує ні self, ні cls; просто функція в просторі імен класу
    @staticmethod
    def is_vegetarian(ingredient):
        return ingredient not in {"шинка", "салямі"}

p = Pizza.margherita()
print(p.describe())
print(Pizza.is_vegetarian("шинка"))  # False
```

| Тип | Перший аргумент | Доступ до екземпляра | Доступ до класу | Коли використовувати |
|---|---|---|---|---|
| звичайний | `self` | ✅ | ✅ (через `type(self)`) | більшість методів |
| `@classmethod` | `cls` | ❌ | ✅ | фабрики, альтернативні конструктори |
| `@staticmethod` | — | ❌ | ❌ | допоміжна логіка, логічно пов'язана з класом |

> Перевага `@classmethod` як фабрики: при наслідуванні `cls` буде підкласом, тож фабрика створить об'єкт правильного типу.

---

## 6. Принцип 1 — Інкапсуляція

**Інкапсуляція** — це об'єднання даних і методів, що з ними працюють, в одному класі **та приховування внутрішньої реалізації**. Зовнішній код взаємодіє з об'єктом через чіткий публічний інтерфейс і не може випадково зламати внутрішній стан.

### Рівні доступу в Python

Python не має жорстких `private`/`protected`, як Java чи C++. Діє принцип **«ми всі тут дорослі»** — домовленості через імена:

| Запис | Значення | Чи доступно ззовні |
|---|---|---|
| `name` | публічний | так |
| `_name` | «захищений» — внутрішній, не чіпати ззовні | так, але не варто |
| `__name` | «приватний» — вмикається **name mangling** | лише як `_Клас__name` |

```python
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner        # публічний
        self._currency = "UAH"    # захищений (домовленість)
        self.__balance = balance  # приватний (name mangling)

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Сума має бути додатною")
        self.__balance += amount

    def get_balance(self):
        return self.__balance

acc = BankAccount("Борис", 100)
acc.deposit(50)
print(acc.get_balance())          # 150
# print(acc.__balance)            # AttributeError
print(acc._BankAccount__balance)  # 150 — обійти можна, але не варто
```

**Name mangling** потрібен передусім не для «секретності», а щоб уникнути конфлікту імен у підкласах.

### Властивості (`@property`) — пітонівський спосіб інкапсуляції

Замість `get_x()` / `set_x()` у Python використовують `@property`: зовні це виглядає як звичайний атрибут, а всередині працює логіка перевірки.

```python
class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius   # одразу проходить через setter

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("Нижче абсолютного нуля!")
        self._celsius = value

    @celsius.deleter
    def celsius(self):
        del self._celsius

    @property
    def fahrenheit(self):        # обчислювана властивість (лише читання)
        return self._celsius * 9 / 5 + 32

t = Temperature(25)
print(t.fahrenheit)   # 77.0
t.celsius = 30        # викликає setter
# t.celsius = -300    # ValueError
# t.fahrenheit = 100  # AttributeError — немає setter
```

**Переваги інкапсуляції:**
- захист інваріантів (баланс не стане від'ємним);
- можна змінити внутрішню реалізацію, не ламаючи зовнішній код;
- простіший для розуміння публічний інтерфейс.

---

## 7. Принцип 2 — Наслідування

**Наслідування** дозволяє створити новий клас (**дочірній, підклас**) на основі наявного (**батьківського, базового, суперкласу**). Дочірній клас отримує всі атрибути й методи батька та може **додавати** нові або **перевизначати** (override) наявні.

Відношення наслідування — це **«є» (is-a)**: *Собака є Твариною*.

```python
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "..."

    def info(self):
        return f"{self.name}: {self.speak()}"

class Dog(Animal):
    def speak(self):               # перевизначення
        return "Гав"

class Cat(Animal):
    def __init__(self, name, indoor=True):
        super().__init__(name)     # виклик конструктора батька
        self.indoor = indoor       # новий атрибут

    def speak(self):
        return "Мяу"

print(Dog("Рекс").info())   # Рекс: Гав
print(Cat("Мурка").info())  # Мурка: Мяу
```

### `super()`

`super()` повертає проксі-об'єкт для виклику методів **наступного класу в MRO** (не просто «батька»!). Завжди використовуйте `super()` замість жорсткого `Animal.__init__(self, ...)` — це критично при множинному наслідуванні.

### Корисні функції

```python
print(isinstance(Dog("x"), Animal))  # True — об'єкт є екземпляром класу або його нащадка
print(issubclass(Dog, Animal))       # True
print(Dog.__bases__)                 # (<class 'Animal'>,)
```

Усі класи в Python 3 неявно наслідуються від `object`.

### Множинне наслідування

Python підтримує наслідування від кількох класів одночасно.

```python
class Flyer:
    def fly(self):
        return "Лечу"

class Swimmer:
    def swim(self):
        return "Пливу"

class Duck(Animal, Flyer, Swimmer):
    def speak(self):
        return "Кря"

d = Duck("Дональд")
print(d.fly(), d.swim(), d.speak())
```

### MRO — Method Resolution Order

Коли метод є в кількох батьках, Python шукає його в порядку, визначеному алгоритмом **C3-лінеаризації**. Подивитися порядок можна так:

```python
print(Duck.__mro__)
# (Duck, Animal, Flyer, Swimmer, object)
```

**Ромбоподібна проблема (diamond problem):**

```python
class A:
    def hello(self): print("A")

class B(A):
    def hello(self):
        print("B"); super().hello()

class C(A):
    def hello(self):
        print("C"); super().hello()

class D(B, C):
    def hello(self):
        print("D"); super().hello()

D().hello()   # D B C A  — кожен клас викликається рівно один раз
print([k.__name__ for k in D.__mro__])  # ['D', 'B', 'C', 'A', 'object']
```

Зверніть увагу: `super()` у `B` викликав `C`, а не `A` — тому що він іде за MRO конкретного об'єкта.

### Міксини (Mixins)

**Міксин** — маленький клас, що додає одну конкретну можливість і не призначений для самостійного використання.

```python
import json

class JsonMixin:
    def to_json(self):
        return json.dumps(self.__dict__, ensure_ascii=False)

class ReprMixin:
    def __repr__(self):
        attrs = ", ".join(f"{k}={v!r}" for k, v in self.__dict__.items())
        return f"{type(self).__name__}({attrs})"

class User(JsonMixin, ReprMixin):
    def __init__(self, name, age):
        self.name, self.age = name, age

u = User("Олена", 28)
print(u.to_json())  # {"name": "Олена", "age": 28}
print(u)            # User(name='Олена', age=28)
```

---

## 8. Принцип 3 — Поліморфізм

**Поліморфізм** («багато форм») — здатність використовувати **один інтерфейс для об'єктів різних типів**. Код викликає метод, не знаючи, якого саме класу об'єкт, — і кожен об'єкт реагує по-своєму.

### 8.1. Поліморфізм через наслідування (перевизначення методів)

```python
animals = [Dog("Рекс"), Cat("Мурка"), Duck("Дональд")]
for a in animals:
    print(a.speak())   # Гав, Мяу, Кря — один виклик, різна поведінка
```

### 8.2. Duck typing — «качина типізація»

> «Якщо щось ходить як качка і крякає як качка — це качка».

У Python важливо **не те, якого типу об'єкт, а які методи він має**. Спільний базовий клас не обов'язковий.

```python
class Robot:
    def speak(self):
        return "Біп-буп"

for thing in [Dog("Рекс"), Robot()]:
    print(thing.speak())   # працює, хоча Robot не наслідує Animal
```

### 8.3. Поліморфізм операторів (перевантаження)

Оператор `+` поводиться по-різному для різних типів: `1 + 2`, `"a" + "b"`, `[1] + [2]`. Свої класи можна навчити працювати з операторами через магічні методи:

```python
class Vector:
    def __init__(self, x, y):
        self.x, self.y = x, y
    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)
    def __repr__(self):
        return f"Vector({self.x}, {self.y})"

print(Vector(1, 2) + Vector(3, 4))   # Vector(4, 6)
```

### 8.4. Поліморфізм вбудованих функцій

`len()`, `str()`, `iter()` працюють з будь-яким об'єктом, що реалізує відповідний магічний метод (`__len__`, `__str__`, `__iter__`).

### 8.5. Перевантаження методів?

Класичного перевантаження (кілька методів з однаковим ім'ям і різними параметрами) у Python **немає** — останнє визначення перезаписує попереднє. Замість цього використовують:
- аргументи за замовчуванням, `*args`, `**kwargs`;
- `functools.singledispatchmethod` — вибір реалізації за типом аргументу.

```python
from functools import singledispatchmethod

class Printer:
    @singledispatchmethod
    def show(self, arg):
        print("Щось:", arg)

    @show.register
    def _(self, arg: int):
        print("Ціле число:", arg)

    @show.register
    def _(self, arg: list):
        print("Список довжини", len(arg))

p = Printer()
p.show(5); p.show([1, 2]); p.show("hi")
```

---

## 9. Принцип 4 — Абстракція

**Абстракція** — виділення **суттєвих** характеристик об'єкта й приховування несуттєвих деталей. Ми описуємо, **що** об'єкт робить, а не **як**.

Приклад з життя: щоб водити машину, достатньо знати кермо, педалі й коробку передач — устрій двигуна знати не обов'язково.

У Python абстракцію реалізують через **абстрактні базові класи (ABC)** з модуля `abc`.

```python
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self) -> float:
        """Повертає площу фігури."""

    @abstractmethod
    def perimeter(self) -> float: ...

    def describe(self):                 # звичайний (конкретний) метод
        return f"{type(self).__name__}: S={self.area():.2f}, P={self.perimeter():.2f}"

class Rectangle(Shape):
    def __init__(self, w, h):
        self.w, self.h = w, h
    def area(self):
        return self.w * self.h
    def perimeter(self):
        return 2 * (self.w + self.h)

class Circle(Shape):
    def __init__(self, r):
        self.r = r
    def area(self):
        from math import pi
        return pi * self.r ** 2
    def perimeter(self):
        from math import pi
        return 2 * pi * self.r

# s = Shape()   # TypeError: Can't instantiate abstract class Shape
for s in [Rectangle(3, 4), Circle(1)]:
    print(s.describe())
```

**Правила ABC:**
- екземпляр абстрактного класу створити не можна;
- підклас мусить реалізувати **всі** абстрактні методи, інакше він теж абстрактний;
- можна робити абстрактні властивості: `@property` + `@abstractmethod`.

### Інкапсуляція vs Абстракція

| | Інкапсуляція | Абстракція |
|---|---|---|
| Суть | **ховає дані** та реалізацію | **ховає складність**, показує суть |
| Рівень | реалізації | проєктування |
| Інструменти | `_`, `__`, `@property` | `ABC`, `@abstractmethod`, протоколи |
| Питання | «Як захистити стан?» | «Що має вміти об'єкт?» |

---

## 10. Магічні (dunder) методи

Методи з подвійними підкресленнями (`__x__`, «dunder» = double underscore) дозволяють об'єктам інтегруватися з синтаксисом і вбудованими функціями Python.

### Створення та представлення

| Метод | Викликається | Призначення |
|---|---|---|
| `__new__(cls, ...)` | створення | створює екземпляр |
| `__init__(self, ...)` | після створення | ініціалізує |
| `__del__(self)` | перед знищенням | фіналізатор (використовувати обережно) |
| `__repr__(self)` | `repr(obj)`, в консолі | однозначне представлення **для розробника** |
| `__str__(self)` | `str(obj)`, `print(obj)` | зручне представлення **для користувача** |
| `__format__(self, spec)` | `f"{obj:spec}"` | форматування |

> Правило: **завжди реалізуйте `__repr__`**. Якщо `__str__` немає, Python використає `__repr__`.

### Порівняння

`__eq__` (`==`), `__ne__` (`!=`), `__lt__` (`<`), `__le__` (`<=`), `__gt__` (`>`), `__ge__` (`>=`).

Декоратор `functools.total_ordering` дозволяє визначити лише `__eq__` і один з `__lt__/__le__/__gt__/__ge__` — решта з'явиться автоматично.

### Хешування

`__hash__` — для використання об'єкта як ключа словника або елемента множини. **Важливо:** якщо ви перевизначили `__eq__`, Python встановлює `__hash__ = None` (об'єкт стає нехешованим), поки ви не визначите `__hash__` явно. Рівні об'єкти повинні мати однаковий хеш.

### Арифметика

| Оператор | Метод | Відображений | На місці |
|---|---|---|---|
| `+` | `__add__` | `__radd__` | `__iadd__` (`+=`) |
| `-` | `__sub__` | `__rsub__` | `__isub__` |
| `*` | `__mul__` | `__rmul__` | `__imul__` |
| `/` | `__truediv__` | `__rtruediv__` | `__itruediv__` |
| `//` | `__floordiv__` | ... | ... |
| `%` | `__mod__` | ... | ... |
| `**` | `__pow__` | ... | ... |
| `@` | `__matmul__` | ... | ... |
| `-x`, `+x`, `abs(x)` | `__neg__`, `__pos__`, `__abs__` | | |

«Відображені» (`__radd__`) викликаються, коли лівий операнд не вміє: `5 + obj` → `obj.__radd__(5)`. Якщо операція не підтримується, метод має повертати `NotImplemented` (а не кидати виняток).

### Контейнери та ітерація

| Метод | Для чого |
|---|---|
| `__len__` | `len(obj)` |
| `__getitem__`, `__setitem__`, `__delitem__` | `obj[key]` |
| `__contains__` | `x in obj` |
| `__iter__`, `__next__` | `for x in obj` |
| `__reversed__` | `reversed(obj)` |
| `__bool__` | `if obj:` |

### Інше

| Метод | Для чого |
|---|---|
| `__call__` | викликати об'єкт як функцію: `obj()` |
| `__enter__`, `__exit__` | контекстний менеджер: `with obj:` |
| `__getattr__` | доступ до **відсутнього** атрибута |
| `__getattribute__` | доступ до **будь-якого** атрибута (обережно!) |
| `__setattr__`, `__delattr__` | присвоєння / видалення атрибута |
| `__get__`, `__set__`, `__delete__` | **дескриптори** (на них побудовані `property`, `classmethod`) |
| `__init_subclass__` | хук при створенні підкласу |
| `__class_getitem__` | `MyClass[int]` (дженерики) |

### Повний приклад

```python
from functools import total_ordering

@total_ordering
class Money:
    def __init__(self, amount, currency="UAH"):
        self.amount = amount
        self.currency = currency

    def __repr__(self):
        return f"Money({self.amount!r}, {self.currency!r})"

    def __str__(self):
        return f"{self.amount:.2f} {self.currency}"

    def __eq__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        return (self.amount, self.currency) == (other.amount, other.currency)

    def __lt__(self, other):
        if not isinstance(other, Money) or self.currency != other.currency:
            return NotImplemented
        return self.amount < other.amount

    def __hash__(self):
        return hash((self.amount, self.currency))

    def __add__(self, other):
        if isinstance(other, Money) and other.currency == self.currency:
            return Money(self.amount + other.amount, self.currency)
        return NotImplemented

    def __radd__(self, other):      # щоб працював sum([...]) (стартує з 0)
        if other == 0:
            return self
        return self.__add__(other)

    def __bool__(self):
        return self.amount != 0

wallet = [Money(100), Money(250.5), Money(49.5)]
print(sum(wallet))           # 400.00 UAH
print(max(wallet))           # 250.50 UAH
print(Money(5) >= Money(3))  # True (з total_ordering)
print({Money(1), Money(1)})  # {Money(1, 'UAH')}
```

### Контекстний менеджер

```python
class Timer:
    def __enter__(self):
        import time
        self.start = time.perf_counter()
        return self
    def __exit__(self, exc_type, exc, tb):
        import time
        self.elapsed = time.perf_counter() - self.start
        print(f"Минуло {self.elapsed:.4f} с")
        return False   # не придушувати винятки

with Timer():
    sum(range(1_000_000))
```

### Ітератор

```python
class Countdown:
    def __init__(self, start):
        self.current = start
    def __iter__(self):
        return self
    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        self.current -= 1
        return self.current + 1

print(list(Countdown(3)))  # [3, 2, 1]
```

### Дескриптори

Дескриптор — об'єкт з методами `__get__`/`__set__`, що керує доступом до атрибута іншого класу. Зручно для повторно використовуваної валідації:

```python
class Positive:
    def __set_name__(self, owner, name):
        self.private = "_" + name
    def __get__(self, obj, objtype=None):
        if obj is None:
            return self
        return getattr(obj, self.private)
    def __set__(self, obj, value):
        if value <= 0:
            raise ValueError(f"{self.private[1:]} має бути > 0")
        setattr(obj, self.private, value)

class Product:
    price = Positive()
    quantity = Positive()
    def __init__(self, price, quantity):
        self.price = price
        self.quantity = quantity

p = Product(10, 3)
# p.price = -1   # ValueError: price має бути > 0
```

---

## 11. Композиція та агрегація

Крім наслідування («є»), об'єкти можуть **містити** інші об'єкти — відношення **«має» (has-a)**.

- **Композиція** — частина не існує без цілого (двигун створюється всередині машини й «живе» разом з нею).
- **Агрегація** — частина існує незалежно (студент може існувати без групи).

```python
class Engine:
    def start(self):
        return "Двигун запущено"

class Car:
    def __init__(self, model):
        self.model = model
        self.engine = Engine()      # композиція

    def start(self):
        return f"{self.model}: {self.engine.start()}"

class Student:
    def __init__(self, name):
        self.name = name

class Group:
    def __init__(self, title, students):
        self.title = title
        self.students = students    # агрегація — студенти створені ззовні

print(Car("Tesla").start())
```

### «Композиція краща за наслідування»

Один із найважливіших принципів проєктування. Наслідування створює жорсткий зв'язок: зміни в базовому класі впливають на всіх нащадків, а глибокі ієрархії важко розуміти. Композиція гнучкіша — компоненти можна замінювати навіть під час виконання.

```python
# Замість ієрархії FlyingDog, SwimmingDog, FlyingSwimmingDog...
class Fly:
    def move(self): return "летить"

class Swim:
    def move(self): return "пливе"

class Creature:
    def __init__(self, name, movement):
        self.name = name
        self.movement = movement   # поведінку «вставляємо»

    def move(self):
        return f"{self.name} {self.movement.move()}"

print(Creature("Качка", Fly()).move())
```

**Коли що:** наслідування — коли є справжнє відношення «є» і підклас може повністю замінити батька; композиція — у всіх інших випадках.

---

## 12. Dataclasses

`@dataclass` (Python 3.7+) автоматично генерує `__init__`, `__repr__`, `__eq__` та за потреби інші методи для класів, що переважно зберігають дані.

```python
from dataclasses import dataclass, field

@dataclass(order=True, frozen=False)
class Employee:
    name: str
    salary: float = 0.0
    skills: list[str] = field(default_factory=list)  # НЕ skills: list = []
    id: int = field(default=0, compare=False, repr=False)

    def __post_init__(self):           # додаткова ініціалізація / валідація
        if self.salary < 0:
            raise ValueError("Зарплата не може бути від'ємною")

e1 = Employee("Анна", 50000, ["Python"])
e2 = Employee("Анна", 50000, ["Python"])
print(e1)          # Employee(name='Анна', salary=50000, skills=['Python'])
print(e1 == e2)    # True
```

Корисні параметри: `frozen=True` (незмінний і хешований об'єкт), `order=True` (порівняння `<`, `>`), `slots=True` (3.10+), `kw_only=True` (3.10+).

Альтернативи: `typing.NamedTuple` (незмінний кортеж з іменами полів), сторонні бібліотеки `attrs` і `pydantic` (з валідацією типів).

---

## 13. `__slots__`

За замовчуванням атрибути екземпляра зберігаються у словнику `__dict__`. `__slots__` фіксує набір атрибутів: економить пам'ять і трохи пришвидшує доступ, але забороняє додавати нові атрибути.

```python
class Point:
    __slots__ = ("x", "y")
    def __init__(self, x, y):
        self.x, self.y = x, y

p = Point(1, 2)
# p.z = 3   # AttributeError
```

Корисно, коли створюються мільйони однотипних об'єктів.

---

## 14. Протоколи та duck typing

`typing.Protocol` (Python 3.8+) — це **структурна типізація**: клас відповідає протоколу, якщо має потрібні методи, **без явного наслідування**. Це формалізований duck typing, який розуміють перевірники типів (mypy, pyright).

```python
from typing import Protocol, runtime_checkable

@runtime_checkable
class Drawable(Protocol):
    def draw(self) -> str: ...

class Square:
    def draw(self) -> str:
        return "■"

class Text:
    def draw(self) -> str:
        return "Привіт"

def render(items: list[Drawable]) -> None:
    for item in items:
        print(item.draw())

render([Square(), Text()])
print(isinstance(Square(), Drawable))  # True (завдяки @runtime_checkable)
```

**ABC vs Protocol:** ABC — номінальна типізація (треба явно наслідувати), Protocol — структурна (достатньо мати методи).

---

## 15. Метакласи (коротко)

Якщо об'єкт — екземпляр класу, то **клас — екземпляр метакласу**. За замовчуванням метаклас усіх класів — `type`.

```python
print(type(int))   # <class 'type'>

# Клас можна створити динамічно:
Hello = type("Hello", (object,), {"greet": lambda self: "Привіт!"})
print(Hello().greet())
```

Власний метаклас дозволяє втручатися в процес створення класів (реєстрація плагінів, автоматична валідація, ORM на кшталт Django). Проте в більшості випадків достатньо простішого `__init_subclass__` або декораторів класів:

```python
class Plugin:
    registry = {}
    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        Plugin.registry[cls.__name__] = cls

class CsvExporter(Plugin): ...
class JsonExporter(Plugin): ...
print(Plugin.registry)  # {'CsvExporter': ..., 'JsonExporter': ...}
```

> «Метакласи — це глибока магія; 99% користувачів не варто про них турбуватися» — Тім Пітерс.

---

## 16. Принципи SOLID

П'ять принципів проєктування, що роблять ООП-код гнучким і підтримуваним.

### S — Single Responsibility (Принцип єдиної відповідальності)

> Клас повинен мати лише **одну причину для зміни**.

```python
# ❌ Погано: звіт і формує дані, і зберігає у файл, і надсилає email
class Report:
    def generate(self): ...
    def save_to_file(self): ...
    def send_email(self): ...

# ✅ Добре: кожен клас робить одну річ
class Report:
    def generate(self): ...

class ReportSaver:
    def save(self, report, path): ...

class EmailSender:
    def send(self, report, to): ...
```

### O — Open/Closed (Принцип відкритості/закритості)

> Класи мають бути **відкриті для розширення, але закриті для модифікації**.

```python
# ❌ Погано: кожна нова фігура вимагає правити функцію
def area(shape):
    if shape.type == "circle": ...
    elif shape.type == "square": ...

# ✅ Добре: нова фігура — новий клас, наявний код не змінюється
class Shape(ABC):
    @abstractmethod
    def area(self): ...

class Triangle(Shape):
    def __init__(self, b, h): self.b, self.h = b, h
    def area(self): return self.b * self.h / 2
```

### L — Liskov Substitution (Принцип підстановки Лісков)

> Об'єкти підкласу повинні **замінювати** об'єкти базового класу **без порушення правильності** програми.

```python
# ❌ Класичне порушення: Квадрат — нащадок Прямокутника
class Rectangle:
    def set_width(self, w): self.w = w
    def set_height(self, h): self.h = h

class Square(Rectangle):
    def set_width(self, w): self.w = self.h = w   # змінює поведінку!
    def set_height(self, h): self.w = self.h = h

# Код, що очікує Rectangle (w=2, h=5 → площа 10), зламається на Square.
# ✅ Рішення: зробити обидва нащадками абстрактного Shape.
```

Ознаки порушення: підклас кидає `NotImplementedError` на методі батька, посилює вимоги до аргументів, послаблює гарантії результату.

### I — Interface Segregation (Принцип розділення інтерфейсів)

> Краще **багато маленьких спеціалізованих інтерфейсів**, ніж один великий. Клієнти не повинні залежати від методів, які не використовують.

```python
# ❌ Погано
class Worker(ABC):
    @abstractmethod
    def work(self): ...
    @abstractmethod
    def eat(self): ...      # робот не їсть!

# ✅ Добре
class Workable(ABC):
    @abstractmethod
    def work(self): ...

class Eatable(ABC):
    @abstractmethod
    def eat(self): ...

class Human(Workable, Eatable):
    def work(self): ...
    def eat(self): ...

class Robot(Workable):
    def work(self): ...
```

### D — Dependency Inversion (Принцип інверсії залежностей)

> Модулі високого рівня не повинні залежати від модулів низького рівня — **обидва мають залежати від абстракцій**.

```python
# ❌ Погано: жорстка прив'язка до MySQL
class UserService:
    def __init__(self):
        self.db = MySQLDatabase()

# ✅ Добре: залежність від абстракції + впровадження залежності (DI)
class Database(Protocol):
    def save(self, data: dict) -> None: ...

class UserService:
    def __init__(self, db: Database):   # передаємо ззовні
        self.db = db

    def register(self, name):
        self.db.save({"name": name})

class PostgresDB:
    def save(self, data): print("Postgres:", data)

class FakeDB:                            # легко підмінити в тестах
    def save(self, data): print("Fake:", data)

UserService(PostgresDB()).register("Ігор")
UserService(FakeDB()).register("Тест")
```

---

## 17. Інші принципи: DRY, KISS, YAGNI

- **DRY** (*Don't Repeat Yourself*) — не повторюйся; спільну логіку виносьте в методи, базові класи або міксини.
- **KISS** (*Keep It Simple, Stupid*) — найпростіше рішення, що працює, зазвичай найкраще. Не будуйте ієрархію з 5 рівнів там, де вистачить функції.
- **YAGNI** (*You Aren't Gonna Need It*) — не додавайте функціональність «на майбутнє».
- **Закон Деметри** («не розмовляй з незнайомцями») — об'єкт має звертатися лише до своїх безпосередніх «друзів»: уникайте ланцюжків `a.b.c.d.do()`.
- **Tell, Don't Ask** — кажіть об'єкту, що зробити (`account.withdraw(100)`), а не витягуйте його дані, щоб вирішувати за нього.
- **Zen of Python** (`import this`): «Простий краще за складний», «Явне краще за неявне», «Пласке краще за вкладене».

---

## 18. Поширені помилки

1. **Змінюваний атрибут класу** (`items = []` в тілі класу) — спільний для всіх екземплярів.
2. **Змінюваний аргумент за замовчуванням**: `def __init__(self, items=[])` → використовуйте `items=None` і `self.items = items or []`.
3. **Забутий `self`** у визначенні методу → `TypeError: takes 0 positional arguments but 1 was given`.
4. **Не викликали `super().__init__()`** у підкласі — атрибути батька не створено.
5. **Перевизначили `__eq__` без `__hash__`** — об'єкт перестає працювати в `set`/`dict`.
6. **Глибокі ієрархії наслідування** — використовуйте композицію.
7. **«Божественний об'єкт»** (God Object) — клас, що робить усе; порушує SRP.
8. **Геттери/сеттери в стилі Java** (`get_name()`, `set_name()`) там, де вистачає звичайного атрибута або `@property`.
9. **Повернення `False` або кидання винятку замість `NotImplemented`** в операторах порівняння/арифметики.
10. **ООП заради ООП** — якщо в класі лише `__init__` і один метод, можливо, це має бути просто функція.

---

## 19. Шпаргалка

```text
Чотири стовпи ООП:
  Інкапсуляція  — дані + методи разом, приховування стану (_x, __x, @property)
  Наслідування  — class Child(Parent), super(), MRO, міксини   (відношення "є")
  Поліморфізм   — один інтерфейс, різна поведінка; duck typing; перевантаження операторів
  Абстракція    — суть без деталей; ABC + @abstractmethod; Protocol

Методи:
  def m(self)              — екземпляра
  @classmethod  m(cls)     — класу (фабрики)
  @staticmethod m()        — утиліта
  @property                — атрибут з логікою

Відношення:
  is-a   → наслідування
  has-a  → композиція / агрегація (частіше краще!)

SOLID:
  S — одна відповідальність
  O — відкритий для розширення, закритий для зміни
  L — підклас замінює батька без сюрпризів
  I — малі інтерфейси
  D — залежність від абстракцій, DI

Корисне:
  @dataclass, __slots__, typing.Protocol, functools.total_ordering,
  isinstance(), issubclass(), Class.__mro__, vars(obj), dir(obj)
```

---

*Корисні джерела: офіційна документація Python — розділ «Classes» (docs.python.org/3/tutorial/classes.html), «Data model» (docs.python.org/3/reference/datamodel.html), модулі `abc`, `dataclasses`, `typing`.*
