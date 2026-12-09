# 13. Декоратори та генератори

## 1. Суть теми

**Генератори** дозволяють отримувати значення поступово, не створюючи наперед усю послідовність результатів. **Декоратори** дозволяють додавати поведінку до функцій: перевірку аргументів, логування, вимірювання часу тощо.

Для розуміння цих механізмів потрібні включення списків, функції як об’єкти та протокол ітерації. Усі приклади нижче розраховані на Python 3. Python-блоки можна запускати окремо; приклади не потребують сторонніх бібліотек.

## 2. List comprehension — включення списку

**List comprehension** створює новий список на основі ітерованого об’єкта, наприклад списку, рядка або `range`.

```text
[expression for item in iterable if condition]
```

Частина `if condition` необов’язкова.

```python
numbers = [0, 4, 3, 2, 3]

# Звичайний цикл.
doubled = []
for number in numbers:
    doubled.append(number * 2)

# Той самий результат через включення списку.
doubled_short = [number * 2 for number in numbers]

print(doubled_short)  # [0, 8, 6, 4, 6]
assert doubled == doubled_short

doubled_odds = [number * 2 for number in range(10) if number % 2 == 1]
print(doubled_odds)  # [2, 6, 10, 14, 18]
```

Включення списку обчислюється одразу та зберігає всі результати в пам’яті. Назва «генератор списку» іноді використовується для цієї конструкції, але її результат — **список**, а не об’єкт-генератор.

## 3. Фільтрація, умовний вираз і вкладені цикли

```python
readings = [-1.2, 0.5, 12, 1.8, -9.0, 5.3]
positive = [value for value in readings if value > 0]
print(positive)  # [0.5, 12, 1.8, 5.3]

labels = ["even" if number % 2 == 0 else "odd" for number in range(4)]
print(labels)  # ['even', 'odd', 'even', 'odd']

pairs = [(letter, number) for letter in "ab" for number in range(2)]
print(pairs)  # [('a', 0), ('a', 1), ('b', 0), ('b', 1)]
```

`if` після `for` відбирає елементи. Вираз `value_if_true if condition else value_if_false` перед `for` визначає значення кожного елемента.

Порядок вкладених `for` відповідає порядку звичайних вкладених циклів. Якщо вираз стає складним для читання, краще використати звичайний цикл.

## 4. zip — паралельний перебір

`zip()` утворює кортежі з відповідних елементів кількох ітерованих об’єктів.

```python
letters = "abcd"
numbers = (10, 20, 30)

print(list(zip(letters, numbers)))
# [('a', 10), ('b', 20), ('c', 30)]

vector_a = [3, 10, 2]
vector_b = [-20, 5, 1]

products = [a * b for a, b in zip(vector_a, vector_b)]
print(products)       # [-60, 50, 2]
print(sum(products))  # -8
```

У Python 3 `zip()` повертає ітератор, який формує результати поступово. За замовчуванням перебір завершується разом із найкоротшим джерелом; зайві елементи довшого джерела не включаються.

Коли однакова довжина є вимогою, у Python 3.10+ можна використати `zip(..., strict=True)`: під час перебору невідповідність довжин викличе `ValueError`.

## 5. Функції як об’єкти

Функцію можна присвоїти змінній, передати іншій функції та повернути як результат.

```python
def double(number):
    return number * 2


def apply(function, value):
    return function(value)


operation = double
print(operation(5))       # 10
print(apply(double, 7))   # 14
```

`double` — посилання на функцію. `double(5)` — виклик функції. Функція, яка приймає іншу функцію або повертає її, називається **функцією вищого порядку**.

## 6. lambda і def

**Lambda** — короткий вираз, який створює функцію.

```python
def add(a, b):
    return a + b


add_short = lambda a, b: a + b

print(add(2, 3))        # 5
print(add_short(2, 3))  # 5

people = [("Vasyl", 27), ("Ihor", 32), ("Dmytro", 25)]
print(sorted(people, key=lambda person: person[1]))
# [('Dmytro', 25), ('Vasyl', 27), ('Ihor', 32)]
```

| `def` | `lambda` |
| --- | --- |
| Створює функцію та прив’язує її до імені | Створює об’єкт функції як результат виразу |
| Тіло може містити багато інструкцій | Тіло складається з одного виразу |
| Для результату використовується `return` | Результат виразу повертається автоматично |
| Підходить для логіки, яку потрібно назвати й пояснити | Зручна для короткого аргументу `key`, `map` або `filter` |

Виклик функції, наприклад `print(...)`, є виразом і дозволений у `lambda`. Інструкції на кшталт `import`, `while` і `raise` у її тілі записати не можна. І `def`, і `lambda` створюють об’єкти функцій.

## 7. map — перетворення елементів

`map(function, iterable)` застосовує функцію до кожного елемента під час перебору результату.

```python
numbers = [0, 4, 3, 2, 3, 1]

mapped = map(lambda number: number * 2, numbers)
print(list(mapped))  # [0, 8, 6, 4, 6, 2]
print(list(mapped))  # [] — ітератор уже вичерпано

print(list(map(str, numbers)))  # ['0', '4', '3', '2', '3', '1']
print(list(map(int, ["1", "2", "3"])))  # [1, 2, 3]
```

Якщо передати кілька джерел, функція отримуватиме відповідні елементи з кожного:

```python
left = [1, 2, 3]
right = [10, 20, 30]
print(list(map(lambda a, b: a + b, left, right)))  # [11, 22, 33]
```

За замовчуванням перебір завершується з найкоротшим джерелом. `map()` у Python 3 повертає **ітератор**, а не список. Для отримання списку потрібен `list(...)`.

## 8. filter — відбір елементів

`filter(function, iterable)` залишає початкові елементи, для яких результат функції перевірки є істинним.

```python
numbers = [-1, 2, -3, 4, -5, 6]

positive = filter(lambda number: number > 0, numbers)
print(list(positive))  # [2, 4, 6]

colors = ["red", "green", "black", "red", "blue"]
print(list(filter(lambda color: color == "red", colors)))
# ['red', 'red']

values = [0, 1, "", "hello", None, [], [2]]
print(list(filter(None, values)))  # [1, 'hello', [2]]
```

У Python 3 `filter()` повертає ітератор. `filter(None, iterable)` відбирає елементи за їхньою власною істинністю. На відміну від `map`, `filter` не замінює значення елементів результатами перевірки.

## 9. reduce — накопичення одного результату

`reduce` потрібно імпортувати з `functools`. Функція послідовно поєднує накопичений результат із наступним елементом.

```python
from functools import reduce

numbers = [47, 11, 42, 13]
total = reduce(lambda accumulator, number: accumulator + number, numbers, 0)
print(total)  # 113

largest = reduce(lambda a, b: a if a > b else b, numbers)
print(largest)  # 47

sentences = ["capitan America", "capitan Jak", "capitan"]
count = reduce(lambda total, text: total + text.count("capitan"), sentences, 0)
print(count)  # 3
```

Для `[1, 2, 3, 4]` без початкового значення додавання виконується як `((1 + 2) + 3) + 4`.

Якщо початкове значення задане, воно використовується перед першим елементом. Для порожнього джерела `reduce` поверне початкове значення; без нього виникне `TypeError`.

Для простих задач часто зрозуміліші `sum(numbers)`, `max(numbers)` або `sum(text.count("capitan") for text in sentences)`. Згортання нескінченного джерела не завершиться, якщо не обмежити його або не перервати обчислення.

## 10. Iterable та iterator

**Ітерований об’єкт (iterable)** — об’єкт, з якого можна отримати ітератор через `iter()`. Приклади: список, кортеж, рядок, словник, множина, `range`.

**Ітератор (iterator)** — об’єкт, який пам’ятає поточний стан перебору й надає наступне значення через `next()`.

```python
numbers = [25, 739, 48]
iterator = iter(numbers)

print(next(iterator))  # 25
print(next(iterator))  # 739
print(next(iterator))  # 48
print(next(iterator, "Кінець"))  # Кінець

print(list(numbers))   # [25, 739, 48]
print(list(iterator))  # []
```

Протокол ітератора:

- `__iter__()` повертає сам ітератор.
- `__next__()` повертає наступне значення або піднімає `StopIteration` після завершення.

Кожен ітератор є ітерованим об’єктом, але не кожен ітерований об’єкт є ітератором. Наприклад, список не підтримує `next(list_object)`, проте дозволяє створювати нові незалежні ітератори.

Перебирати можна й нескінченні послідовності: ітератор не обов’язково має скінченну кількість значень. `iter()` також підтримує старий протокол послідовності через `__getitem__()` із цілими індексами від нуля.

## 11. Як працює for і StopIteration

Концептуально цикл `for` отримує ітератор і викликає `next()`, доки не виникне `StopIteration`.

```python
iterator = iter("cat")

while True:
    try:
        character = next(iterator)
    except StopIteration:
        break
    print(character)
# c
# a
# t
```

`StopIteration` означає завершення перебору. Звичайний `for` обробляє його автоматично. `next(iterator, default)` дозволяє отримати запасне значення замість цього винятку.

Словник за замовчуванням перебирається за ключами. Для значень використовують `.values()`, для пар — `.items()`.

## 12. Власний ітератор

```python
class CountTo:
    def __init__(self, limit):
        self.current = 1
        self.limit = limit

    def __iter__(self):
        return self

    def __next__(self):
        if self.current > self.limit:
            raise StopIteration
        value = self.current
        self.current += 1
        return value


counter = CountTo(3)
print(next(counter))  # 1
print(list(counter))  # [2, 3]
print(list(counter))  # []
```

Стан створюється в `__init__()`. Метод `__iter__()` не повинен починати цей ітератор заново: повторний `iter(counter)` повертає той самий об’єкт у поточному стані.

Для нового проходу тут потрібно створити новий `CountTo(3)`. Для контейнера, який підтримує незалежні проходи, `__iter__()` може створювати новий окремий ітератор.

## 13. Генераторна функція та yield

**Генераторна функція** — функція, яка містить `yield`. Її виклик створює об’єкт-генератор, що є ітератором. Тіло починає виконуватися при першому запиті значення.

```python
def letters():
    print("Початок виконання")
    yield "a"
    yield "b"
    yield "c"


generator = letters()  # Повідомлення ще не друкується.
print(next(generator))
# Початок виконання
# a
print(next(generator))  # b
print(list(generator))  # ['c']
print(list(generator))  # []
```

Коли виконання доходить до `yield`, генератор повертає значення та призупиняється. Наступний `next()` продовжує виконання після цього `yield`; локальні змінні та позиція виконання зберігаються.

## 14. yield і return

| `yield` | `return` |
| --- | --- |
| Видає чергове значення генератора | Завершує поточний виклик функції |
| Призупиняє виконання генератора | У генераторі завершує перебір |
| Дозволяє продовжити виконання через `next()` | Після завершення генератор не відновиться |

```python
def countdown(number):
    while number > 0:
        yield number
        number -= 1
    return


print(list(countdown(4)))  # [4, 3, 2, 1]
print(list(countdown(0)))  # []
```

Завершення тіла генераторної функції також завершує перебір. Усередині генератора для цього слід використовувати `return` або кінець функції, а не явний `raise StopIteration`: останній призведе до `RuntimeError`, якщо вийде за межі генератора.

`return value` у генераторі не видає черговий елемент: це значення стає атрибутом `value` завершального винятку `StopIteration`. Звичайний цикл `for` його не включає до результатів.

## 15. Генератор замість класу-ітератора

```python
def count_to(limit):
    current = 1
    while current <= limit:
        yield current
        current += 1


print(list(count_to(3)))  # [1, 2, 3]


def reverse_text(text):
    for index in range(len(text) - 1, -1, -1):
        yield text[index]


print(list(reverse_text("hello")))  # ['o', 'l', 'l', 'e', 'h']
```

Генератор автоматично реалізує протокол ітератора. Не потрібно вручну писати `__iter__()`, `__next__()` і зберігати стан в атрибутах класу.

`range()` — ітерований об’єкт, який представляє діапазон, але не є генератором або ітератором. Для отримання його ітератора використовують `iter(range(...))`.

## 16. Generator expression — вираз генератора

```python
squares_list = [number * number for number in range(1, 10)]
squares_generator = (number * number for number in range(1, 10))

print(squares_list)             # [1, 4, 9, 16, 25, 36, 49, 64, 81]
print(next(squares_generator))  # 1
print(list(squares_generator))  # [4, 9, 16, 25, 36, 49, 64, 81]

print(sum(number * number for number in range(1, 10)))  # 285
```

| Властивість | List comprehension | Generator expression |
| --- | --- | --- |
| Запис | `[expression for ...]` | `(expression for ...)` |
| Результат | Список | Генератор |
| Обчислення елементів | Одразу | Під час перебору |
| Повторний прохід | Так | Після вичерпання потрібен новий генератор |
| Індекси та `len()` | Підтримуються | Безпосередньо не підтримуються |
| Зберігання результатів | Усі елементи списку | Поточний стан обчислення |

Коли генераторний вираз є єдиним аргументом виклику, окрема пара дужок навколо нього не потрібна, як у `sum(...)` вище.

Ліве джерело `for` обчислюється під час створення виразу генератора. Перетворення та фільтрація елементів виконуються пізніше, при його переборі.

## 17. Одноразовий перебір і використання пам’яті

```python
generator = (number * number for number in range(3))

print(list(generator))  # [0, 1, 4]
print(list(generator))  # []

# Для нового проходу створюємо новий об’єкт.
generator = (number * number for number in range(3))
print(sum(generator))   # 5
```

Перетворення через `list(generator)` вичерпує генератор і зберігає результати в списку. Це прибирає перевагу поступового споживання результатів, якщо одразу потрібна вся колекція.

Генератори можуть зменшувати використання пам’яті, але не обов’язково працюють швидше за списки. Вони також можуть утримувати посилання на великі об’єкти-джерела. `sys.getsizeof()` показує розмір самого об’єкта, а не всю пам’ять, пов’язану з ним.

## 18. Нескінченні генератори й yield from

```python
from itertools import islice


def natural_numbers():
    number = 1
    while True:
        yield number
        number += 1


print(list(islice(natural_numbers(), 5)))  # [1, 2, 3, 4, 5]


def combine(first, second):
    yield from first
    yield from second


print(list(combine([1, 2], [3, 4])))  # [1, 2, 3, 4]
```

`islice()` обмежує кількість спожитих елементів. Не слід передавати нескінченний генератор у `list()` або `sum()` без обмеження.

`yield from iterable` передає елементи іншого ітерованого об’єкта. Для простого перебору це коротший запис циклу `for item in iterable: yield item`.

## 19. Замикання — основа декораторів

**Замикання (closure)** — функція, яка зберігає доступ до змінних із зовнішньої функції навіть після завершення її виклику.

```python
def make_multiplier(factor):
    def multiply(number):
        return number * factor
    return multiply


double = make_multiplier(2)
triple = make_multiplier(3)

print(double(5))  # 10
print(triple(5))  # 15
```

`multiply` використовує `factor` зі свого зовнішнього оточення. У декораторі внутрішня функція так само зберігає посилання на функцію, яку вона обгортає.

## 20. Що таке декоратор

**Декоратор** — викличний об’єкт, який приймає функцію або клас і повертає об’єкт, що використовуватиметься замість них. Типовий декоратор функції повертає функцію-обгортку (**wrapper**).

```python
def make_pretty(function):
    def wrapper():
        print("Перед викликом")
        result = function()
        print("Після виклику")
        return result
    return wrapper


@make_pretty
def ordinary():
    print("Виконується функція")
    return "done"


print(ordinary())
# Перед викликом
# Виконується функція
# Після виклику
# done
```

Запис із `@make_pretty` відповідає переприсвоєнню `ordinary = make_pretty(ordinary)` після визначення функції.

Декоратор застосовується, коли виконується інструкція визначення функції, наприклад під час імпорту модуля. Тіло обгортки виконується вже під час виклику декорованої функції.

## 21. Аргументи, результат і functools.wraps

Універсальна обгортка передає позиційні та іменовані аргументи через `*args` і `**kwargs`.

```python
from functools import wraps


def announce(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        print(f"Виклик: {function.__name__}")
        return function(*args, **kwargs)
    return wrapper


@announce
def add(a, b=0):
    """Повертає суму двох чисел."""
    return a + b


print(add(2, b=3))  # Спочатку повідомлення, потім 5.
print(add.__name__)  # add
print(add.__doc__)   # Повертає суму двох чисел.
```

`return function(*args, **kwargs)` передає результат вихідної функції. Без `return` обгортка повернула б `None`.

`@wraps(function)` зберігає важливі метадані, зокрема `__name__` та `__doc__`, і додає посилання `__wrapped__` на обгорнуту функцію. `wraps` не передає аргументи замість обгортки: виклик функції все одно потрібно написати явно.

## 22. Перевірка аргументів у декораторі

```python
from functools import wraps


def smart_divide(function):
    @wraps(function)
    def wrapper(a, b):
        if b == 0:
            print("Не можна ділити на нуль")
            return None
        return function(a, b)
    return wrapper


@smart_divide
def divide(a, b):
    return a / b


print(divide(2, 5))  # 0.4
print(divide(2, 0))
# Не можна ділити на нуль
# None
```

Цей декоратор розрахований саме на функцію з аргументами `a` і `b`. Повернення `None` при нульовому знаменнику — обрана поведінка прикладу. В іншому застосунку можна підняти виняток, але це має бути частиною зрозумілого контракту функції.

## 23. Кілька декораторів і порядок виконання

```python
from functools import wraps


def star(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        print("*" * 10)
        result = function(*args, **kwargs)
        print("*" * 10)
        return result
    return wrapper


def percent(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        print("%" * 10)
        result = function(*args, **kwargs)
        print("%" * 10)
        return result
    return wrapper


@star
@percent
def printer(message):
    print(message)


printer("Hello")
# **********
# %%%%%%%%%%
# Hello
# %%%%%%%%%%
# **********
```

Функції-декоратори застосовуються **знизу вгору**: `printer = star(percent(printer))`. Під час виклику спочатку починає працювати зовнішня обгортка `star`, потім `percent`, потім вихідна функція. Код після виклику виконується у зворотному порядку.

Якщо поміняти декоратори місцями, зовнішнім оформленням стануть знаки `%`. У наведених обгортках код після `function(...)` виконається лише за успішного повернення; для гарантованої дії при винятку потрібен `try/finally`.

## 24. Декоратор із власними параметрами

Для запису `@repeat(3)` потрібна **фабрика декораторів**: зовнішня функція отримує налаштування та повертає декоратор.

```python
from functools import wraps


def repeat(times):
    if not isinstance(times, int) or times < 1:
        raise ValueError("Кількість повторень має бути додатним цілим числом")

    def decorator(function):
        @wraps(function)
        def wrapper(*args, **kwargs):
            result = None
            for _ in range(times):
                result = function(*args, **kwargs)
            return result
        return wrapper
    return decorator


@repeat(3)
def greet(name):
    print(f"Привіт, {name}!")
    return name


result = greet("Оля")  # Три привітання.
assert result == "Оля"
```

Три рівні: `repeat(times)` приймає параметр, `decorator(function)` приймає функцію, `wrapper(*args, **kwargs)` виконується при її виклику. Тут повертається результат останнього повторення.

## 25. Типові помилки

- Вважати `map()`, `filter()` або `zip()` готовими списками у Python 3.
- Плутати список, ітерований об’єкт та ітератор.
- Очікувати початку перебору після виклику `iter()` для вже частково спожитого ітератора.
- Намагатися повторно прочитати вичерпаний генератор без створення нового.
- Очікувати виконання тіла генераторної функції одразу під час її виклику.
- Використовувати `return` замість `yield`, коли потрібно видати кілька значень.
- Явно піднімати `StopIteration` усередині генератора замість завершення функції.
- Перетворювати нескінченний генератор на список.
- Вважати, що генератор завжди швидший за список.
- Повертати `wrapper()` замість `wrapper` із декоратора: це передчасно викликає обгортку.
- Забувати передати `*args`, `**kwargs` або повернути результат вихідної функції.
- Ігнорувати порядок декораторів та втрачати метадані без `functools.wraps`.

## 26. Завдання для практики

- [ ] Перетворити список імен на список значень `hash(name)` за допомогою `map`. Значення хешів рядків можуть відрізнятися між запусками; це не постійні ідентифікатори.
- [ ] Зі списку кольорів відібрати всі значення `'red'` через `filter`.
- [ ] Перетворити список рядків `['1', '2', '3', '4', '5', '7']` на цілі числа: спочатку через цикл та `append`, потім через `map`.
- [ ] Перевести милі в кілометри з навчальним коефіцієнтом `1.6`: використати `map` зі звичайною функцією та з `lambda`.
- [ ] Знайти найбільший елемент непорожнього списку через `reduce`.
- [ ] Написати генератор, подібний до `range`, з параметрами `start`, `stop`, `step`; підтримати від’ємний крок і відхилити нульовий.
- [ ] За допомогою кількох декораторів сформувати виведення сендвіча з хлібом, помідорами, м’ясом і салатом; перевірити вплив порядку декораторів.

## 27. Питання для самоперевірки

1. Чим відрізняються list comprehension і generator expression?
2. Що відбудеться, якщо джерела `zip()` мають різну довжину?
3. Що повертають `map()` і `filter()` у Python 3?
4. Навіщо потрібне початкове значення `reduce()`?
5. Чим iterable відрізняється від iterator?
6. Які методи реалізують протокол ітератора?
7. Як `for` розуміє, що значення закінчилися?
8. Коли починає виконуватися тіло генераторної функції?
9. Що зберігає генератор між двома викликами `next()`?
10. Чому повторний `list(generator)` може повернути порожній список?
11. Чим `yield` відрізняється від `return`?
12. Як записати застосування декоратора без символу `@`?
13. Навіщо обгортці потрібні `*args`, `**kwargs`, `return` і `wraps`?
14. У якому порядку застосовуються декоратори `@first` і `@second`?
15. Чим декоратор `@decorator` відрізняється від фабрики `@decorator(value)`?
