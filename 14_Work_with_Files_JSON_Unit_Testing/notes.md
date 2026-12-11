# 14. Робота з файлами. JSON. Модульне тестування

## 1. Суть теми

Файли зберігають дані між запусками програми. **JSON** — текстовий формат для збереження й обміну структурованими даними. **Unit testing** — автоматизована перевірка поведінки окремих функцій або класів.

Конспект за презентацією `+14_File_and_Testing.pdf` (Liubov Koliasa), з поясненнями та прикладами для Python 3. Модулі `json`, `unittest`, `pathlib` і `tempfile` входять до стандартної бібліотеки.

## 2. Життєвий цикл роботи з файлом

1. Відкрити файл через `open()`.
2. Прочитати або записати дані.
3. Закрити файл, звільнивши пов’язані ресурси.

```python
with open("example.txt", "w", encoding="utf-8") as file:
    file.write("Привіт, Python!\n")

with open("example.txt", "r", encoding="utf-8") as file:
    text = file.read()

print(text, end="")  # Привіт, Python!
```

`open()` повертає файловий об’єкт. Після виходу з блоку `with` файл закривається автоматично, зокрема якщо всередині виник виняток. Змінна `text` після закриття файлу залишається доступною.

## 3. Шляхи до файлів

**Відносний шлях** обчислюється від поточної робочої папки процесу. Вона може відрізнятися від папки зі скриптом. **Абсолютний шлях** задає повне розташування файлу.

```python
from pathlib import Path

print(Path.cwd())  # Поточна робоча папка.

path = Path("data") / "users.json"
print(path)       # data/users.json на macOS/Linux.
print(path.name)  # users.json
print(path.suffix)  # .json
```

У скрипті шлях до сусіднього файлу можна побудувати через `Path(__file__).resolve().parent / "users.json"`. Змінна `__file__` зазвичай не визначена в інтерактивній консолі та notebook.

`open()` створює файл у відповідному режимі, але не створює відсутні батьківські папки. Для них можна використати `path.parent.mkdir(parents=True, exist_ok=True)`.

## 4. Режими відкриття

| Режим | Читання | Запис | Створює відсутній файл | Якщо файл уже існує |
| --- | --- | --- | --- | --- |
| `r` | Так | Ні | Ні | Читає з початку |
| `w` | Ні | Так | Так | Одразу очищує вміст |
| `a` | Ні | Так | Так | Дописує в кінець |
| `x` | Ні | Так | Так | Піднімає `FileExistsError` |
| `r+` | Так | Так | Ні | Не очищує; початкова позиція — початок |
| `w+` | Так | Так | Так | Одразу очищує вміст |
| `a+` | Так | Так | Так | Записи додаються в кінець |

Додаткові позначення:

- `t` — текстовий режим, типовий; читає та записує `str`.
- `b` — двійковий режим; читає та записує `bytes`.
- `+` — додає можливість і читати, і записувати.

`open("data.txt")` еквівалентне `open("data.txt", "rt")`. Можливі комбінації: `rb`, `wb`, `r+b` тощо.

**`w` і `w+` видаляють попередній вміст уже під час відкриття**, навіть якщо далі не викликати `write()`. Режим `r+` перезаписує дані в поточній позиції, а не вставляє їх зі зсувом решти файлу. Для читання наявного вмісту після відкриття в `a+` потрібно перейти на початок через `seek(0)`.

## 5. Текст, байти та кодування

Кодування визначає, як символи тексту перетворюються на байти. Для навчальних текстових файлів явно використовуємо UTF-8.

```python
message = "Привіт"
encoded = message.encode("utf-8")

print(type(message))  # <class 'str'>
print(type(encoded))  # <class 'bytes'>
print(encoded.decode("utf-8"))  # Привіт

with open("message.bin", "wb") as file:
    file.write(encoded)

with open("message.bin", "rb") as file:
    restored = file.read().decode("utf-8")

assert restored == message
```

У двійковому режимі параметр `encoding` не передають. Запис `bytes` у текстовий файл або `str` у двійковий спричинить `TypeError`.

## 6. Читання: read, readline, readlines та цикл

| Операція | Результат у текстовому режимі |
| --- | --- |
| `file.read()` | Увесь залишок файлу як `str` |
| `file.read(n)` | Не більше ніж `n` символів із поточної позиції |
| `file.readline()` | Один рядок, зазвичай разом із `\n` |
| `file.readlines()` | Список усіх решти рядків |
| `for line in file` | Послідовний перебір рядків |

```python
with open("lines.txt", "w", encoding="utf-8") as file:
    file.write("first\nsecond\nthird\n")

with open("lines.txt", encoding="utf-8") as file:
    print(repr(file.read(2)))     # 'fi'
    print(repr(file.readline()))  # 'rst\n'
    print(file.readlines())      # ['second\n', 'third\n']
    print(repr(file.read()))     # '' — кінець файлу.

with open("lines.txt", encoding="utf-8") as file:
    for line in file:
        print(line.rstrip("\n"))
```

Читання змінює поточну позицію. Повторний `read()` після кінця файлу повертає `''` у текстовому режимі або `b''` у двійковому. Порожній рядок у текстовому файлі зазвичай читається як `'\n'`, що відрізняється від кінця файлу.

`readline(n)` обмежує довжину одного прочитаного рядка. У `readlines(hint)` аргумент є приблизною межею сумарного обсягу, після якої читання рядків припиняється; це не кількість рядків. У текстовому режимі розмір читання вимірюється символами, у двійковому — байтами.

Для великих текстових файлів зручно перебирати рядки циклом, не завантажуючи весь вміст у пам’ять. `strip()` прибирає також пробіли й табуляцію на краях, тому для видалення лише завершення рядка тут використано `rstrip("\n")`.

## 7. Запис: write та writelines

```python
with open("notes.txt", "w", encoding="utf-8") as file:
    count = file.write("Перший рядок\n")
    print(count)  # 13 символів, включно з \n.
    file.writelines(["Другий рядок\n", "Третій рядок\n"])

with open("notes.txt", "a", encoding="utf-8") as file:
    file.write("Доданий рядок\n")
```

`write()` повертає кількість записаних символів у текстовому режимі або байтів у двійковому. `writelines()` записує послідовність рядків, повертає `None` та **не додає розділювачі автоматично**. Символ `\n` потрібно додавати самостійно.

Для чисел спочатку потрібне перетворення на рядок, наприклад `file.write(str(42))`. Також можна писати `print("Результат:", 42, file=file)`: `print()` сам додає завершення рядка.

## 8. Позиція, можливості потоку й закриття

```python
with open("position.txt", "w+", encoding="utf-8") as file:
    file.write("Python")
    position = file.tell()
    print(file.readable())  # True
    print(file.writable())  # True
    file.seek(0)
    print(file.read(2))     # Py
    file.seek(position)
    print(repr(file.read()))  # ''

print(file.closed)  # True
```

`tell()` повідомляє поточну позицію, `seek()` змінює її. У текстовому потоці значення `tell()` — позиційний маркер, який не слід вважати індексом символу; надійно переходити на початок через `seek(0)` або до раніше отриманого маркера. Довільні відносні зсуви зручніше виконувати у двійковому режимі.

`close()` закриває файл і скидає буфери запису. Повторний `close()` не має ефекту; операція читання чи запису після закриття спричинить `ValueError`.

Альтернатива `with` — явне закриття через `finally`:

```python
file = open("example.txt", "w", encoding="utf-8")
try:
    file.write("Приклад\n")
finally:
    file.close()
```

Покладатися на збирач сміття для своєчасного закриття файлу не слід. Звичайний `close()` після операцій може не виконатися через виняток, тому перевагу зазвичай має `with`.

## 9. Винятки під час роботи з файлами

| Виняток | Типова причина |
| --- | --- |
| `FileNotFoundError` | Файл або батьківська папка відсутні |
| `FileExistsError` | Відкриття наявного файлу в режимі `x` |
| `PermissionError` | Немає потрібних прав доступу |
| `IsADirectoryError` | Замість звичайного файлу відкривають папку |
| `UnicodeDecodeError` | Байти не можна декодувати вибраним кодуванням |

```python
try:
    with open("missing.txt", encoding="utf-8") as file:
        text = file.read()
except FileNotFoundError:
    print("Файл не знайдено")
except UnicodeDecodeError:
    print("Не вдалося прочитати текст у UTF-8")
```

Перші чотири винятки в таблиці належать до сімейства `OSError`. `UnicodeDecodeError` — до `UnicodeError`, який успадковує `ValueError`. Обробляти потрібно ті помилки, для яких програма має визначену поведінку.

## 10. Що таке JSON

**JSON (JavaScript Object Notation)** — незалежний від мови текстовий формат даних. Він підтримує об’єкти, масиви, рядки, числа, логічні значення та `null`.

```json
{
  "firstName": "Ivan",
  "lastName": "King",
  "hobbies": ["reading", "traveling", "singing"],
  "age": 33,
  "children": [
    {"firstName": "Vira", "age": 3},
    {"firstName": "Maksym", "age": 5}
  ],
  "active": true,
  "phone": null
}
```

Правила синтаксису:

- Ключі об’єкта — рядки в **подвійних лапках**.
- Рядкові значення також записують у подвійних лапках.
- Об’єкт має вигляд `{}`, масив — `[]`.
- Логічні значення та порожнє значення: `true`, `false`, `null`.
- Коментарі та кома після останнього елемента не дозволені.

JSON-текст схожий на літерал словника Python, але має інші правила синтаксису. Для його розбору використовують `json`, а не `eval()`.

## 11. Відповідність типів JSON і Python

| JSON | Python після декодування |
| --- | --- |
| object | `dict` |
| array | `list` |
| string | `str` |
| ціле число | `int` |
| число з дробовою частиною або експонентою | `float` |
| `true` / `false` | `True` / `False` |
| `null` | `None` |

При кодуванні і список, і кортеж перетворюються на JSON-масив. Після зворотного читання масив стане списком — тип кортежу не відновлюється автоматично. Множини, `bytes`, дати та власні об’єкти стандартний кодувальник без додаткової логіки не підтримує.

Ключі JSON-об’єктів завжди рядкові. Наприклад, словник `{1: "one"}` після запису та читання стане `{"1": "one"}`. Для передбачуваного обміну краще одразу використовувати рядкові ключі.

## 12. Чотири основні функції json

| Функція | Що приймає | Результат |
| --- | --- | --- |
| `json.loads(text)` | JSON-текст | Python-об’єкт |
| `json.load(file)` | Відкритий файл із JSON | Python-об’єкт |
| `json.dumps(data)` | Python-об’єкт | Рядок `str` із JSON |
| `json.dump(data, file)` | Python-об’єкт і відкритий файл | Записує JSON у файл, повертає `None` |

Літера **`s`** допомагає запам’ятати варіант для рядка: `loads` / `dumps`. **Серіалізація** перетворює дані на формат збереження, **десеріалізація** відновлює з нього об’єкти.

```python
import json

text = '{"name": "Liubov", "age": 25, "city": "Lviv"}'
person = json.loads(text)

print(type(person))  # <class 'dict'>
print(person["age"])  # 25

encoded = json.dumps(person, ensure_ascii=False, indent=2)
print(type(encoded))  # <class 'str'>
assert json.loads(encoded) == person
```

`loads()` повертає словник, лише якщо кореневе значення JSON є об’єктом. Для `'[1, 2]'` результатом буде список, для `'42'` — число, для `'null'` — `None`.

## 13. Запис і читання JSON-файлу

```python
import json

data = {
    "name": "Любов",
    "age": 35,
    "city": "Львів",
    "children": [{"name": "Максим", "age": 6}],
}

with open("person.json", "w", encoding="utf-8") as file:
    json.dump(data, file, ensure_ascii=False, indent=2)

with open("person.json", "r", encoding="utf-8") as file:
    restored = json.load(file)

print(restored["children"][0]["name"])  # Максим
assert restored == data
```

Корисні параметри запису:

- `ensure_ascii=False` — залишає українські символи видимими; типове `True` записує їх через escape-послідовності `\uXXXX`.
- `indent=2` — додає відступи для зручного читання.
- `sort_keys=True` — сортує ключі об’єктів у результаті.
- `allow_nan=False` — відхиляє `NaN` і нескінченності, які не є числами стандартного JSON.

`ensure_ascii` не визначає кодування файлу: його задають у `open(..., encoding="utf-8")`.

## 14. Помилки та оновлення JSON

Некоректний синтаксис спричиняє `json.JSONDecodeError`. Це, зокрема, трапляється для порожнього файлу, одинарних лапок, зайвої коми або кількох JSON-документів поспіль.

```python
import json

try:
    json.loads('{"age": 25,}')
except json.JSONDecodeError as error:
    print(f"Некоректний JSON: рядок {error.lineno}, стовпець {error.colno}")
```

Успішний розбір JSON не перевіряє структуру даних для вашої задачі: наявність потрібних ключів і типи значень перевіряють окремо.

Для оновлення звичайного JSON-файлу читають об’єкт, змінюють його й записують повний документ заново. Простий `json.dump()` у режимі `a` додасть ще один документ і зазвичай зіпсує формат для `json.load()`.

```python
import json

# Приклад продовжує роботу з person.json із попереднього розділу.
with open("person.json", encoding="utf-8") as file:
    person = json.load(file)

person["age"] += 1

with open("person.json", "w", encoding="utf-8") as file:
    json.dump(person, file, ensure_ascii=False, indent=2)
```

## 15. Що перевіряє unit test

**Модульний тест** перевіряє окрему одиницю поведінки — наприклад, результат функції або зміну стану об’єкта. Тест задає відомі вхідні дані, виконує дію та порівнює фактичний результат з очікуваним.

Три кроки тесту (**Arrange — Act — Assert**):

1. Підготувати дані та потрібні об’єкти.
2. Викликати функцію або метод.
3. Перевірити результат, стан чи очікуваний виняток.

Виведення через `print()` саме по собі не робить автоматичної перевірки. Тест має завершитися помилкою, коли поведінка відрізняється від очікуваної. Проходження тестів підтверджує перевірені сценарії, але не доводить відсутності всіх можливих помилок.

## 16. Перший набір тестів unittest

У прикладі нижче потрібно створити два файли в одній папці. Це навчальні приклади для копіювання; до конспекту окремі `.py`-файли не додаються.

Файл `calculator.py`:

```python
def add(a, b):
    return a + b


def divide(a, b):
    if b == 0:
        raise ValueError("Дільник не може дорівнювати нулю")
    return a / b
```

Файл `test_calculator.py`:

```python
import unittest

from calculator import add, divide


class TestCalculator(unittest.TestCase):
    def test_add_positive_numbers(self):
        # Arrange: готуємо дані.
        first, second = 2, 3

        # Act: виконуємо дію.
        result = add(first, second)

        # Assert: перевіряємо результат.
        self.assertEqual(result, 5)

    def test_add_negative_numbers(self):
        self.assertEqual(add(-2, -3), -5)

    def test_add_zero(self):
        self.assertEqual(add(5, 0), 5)

    def test_divide(self):
        self.assertEqual(divide(10, 2), 5)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            divide(10, 0)


if __name__ == "__main__":
    unittest.main()
```

Клас успадковує `unittest.TestCase`. Методи тестів починаються з `test_`, тому їх знаходить стандартний завантажувач. Блок із `__name__` запускає тести при прямому виконанні файлу, але не під час імпорту.

## 17. Запуск тестів і читання результатів

Команди виконують із папки, де лежать обидва файли прикладу:

```bash
python3 -m unittest -v test_calculator
python3 -m unittest test_calculator.TestCalculator.test_add_zero
python3 -m unittest discover -s . -p 'test_*.py' -v
```

Перша команда запускає модуль із докладним виведенням, друга — один тест, третя — пошук тестів за шаблоном імен файлів. Альтернатива для прямого запуску: `python3 test_calculator.py`.

- `OK` — усі запущені тести пройшли.
- `FAIL` / `F` — перевірка не виконалася, наприклад очікували `5`, а отримали `6`.
- `ERROR` / `E` — виник неочікуваний виняток, наприклад помилка імпорту чи `KeyError`.
- `Ran 0 tests` — тести не було знайдено; це не перевірка вашої логіки.

## 18. Основні перевірки TestCase

Методи викликають через `self`, наприклад `self.assertEqual(actual, expected)`. Більшість перевірок мають необов’язковий параметр `msg` для пояснення помилки.

| Метод | Що перевіряє |
| --- | --- |
| `assertEqual(a, b)` / `assertNotEqual(a, b)` | Рівність / нерівність значень |
| `assertTrue(value)` / `assertFalse(value)` | Істинність / хибність значення |
| `assertIs(a, b)` / `assertIsNot(a, b)` | Чи це той самий об’єкт / різні об’єкти |
| `assertIsNone(value)` / `assertIsNotNone(value)` | Чи значення є `None` / не є `None` |
| `assertIsInstance(obj, cls)` / `assertNotIsInstance(obj, cls)` | Належність / неналежність до типу |
| `assertIn(item, collection)` / `assertNotIn(item, collection)` | Наявність / відсутність елемента |
| `assertGreater(a, b)` / `assertGreaterEqual(a, b)` | `a > b` / `a >= b` |
| `assertLess(a, b)` / `assertLessEqual(a, b)` | `a < b` / `a <= b` |
| `assertAlmostEqual(a, b)` / `assertNotAlmostEqual(a, b)` | Наближена рівність / нерівність чисел |
| `assertCountEqual(a, b)` | Однакові елементи з однаковою кількістю повторень, незалежно від порядку |
| `assertRaises(ExceptionType)` | Очікуваний виняток |

`assertTrue(value)` перевіряє `bool(value)`, а не тотожність `value is True`. Наприклад, непорожній список проходить цю перевірку.

Для `float` часто потрібен `assertAlmostEqual`: значення `0.1 + 0.2` може відрізнятися від `0.3` через двійкове представлення. Можна задати `places=7` або абсолютну допустиму різницю `delta=1e-9`; разом їх не передають.

Окремі методи для колекцій: `assertDictEqual`, `assertListEqual`, `assertTupleEqual`, `assertSetEqual`, `assertSequenceEqual`; для багаторядкових рядків — `assertMultiLineEqual`. Вони дають змістовні повідомлення про відмінності. `assertEqual()` також уміє добирати спеціалізовані перевірки для багатьох вбудованих типів.

**Уточнення до таблиць у PDF:** у Python 3 для порівняння елементів без урахування порядку використовують `assertCountEqual`, а не назву `assertItemsEqual` зі слайдів. `assertDictContainsSubset` не слід використовувати; потрібні ключі та значення можна перевірити окремо:

```python
import unittest


class TestAssertions(unittest.TestCase):
    def test_dictionary_subset(self):
        expected = {"name": "Ivan"}
        actual = {"name": "Ivan", "age": 33}
        for key, value in expected.items():
            self.assertIn(key, actual)
            self.assertEqual(actual[key], value)

    def test_numbers_and_collections(self):
        self.assertAlmostEqual(0.1 + 0.2, 0.3, delta=1e-9)
        self.assertCountEqual([1, 2, 2], [2, 1, 2])
        self.assertIsNone(None)
```

## 19. Підготовка та очищення: setUp, tearDown

`setUp()` виконується перед кожним тестовим методом. `tearDown()` — після кожного, якщо `setUp()` успішно завершився, зокрема після невдалої перевірки в тесті. Ці методи використовують для підготовки початкового стану й очищення ресурсів.

```python
import unittest


class TestList(unittest.TestCase):
    def setUp(self):
        self.items = [1, 2, 3]

    def test_append(self):
        self.items.append(4)
        self.assertEqual(self.items, [1, 2, 3, 4])

    def test_pop(self):
        result = self.items.pop()
        self.assertEqual(result, 3)
        self.assertEqual(self.items, [1, 2])
```

Кожен тест отримує свіжий список із `setUp()`, тому результат не залежить від порядку виконання. `setUpClass()` і `tearDownClass()` працюють один раз на клас та оголошуються через `@classmethod`.

## 20. Тестування запису й читання JSON

Для файлів у тестах зручно створювати тимчасову папку. Це дозволяє перевіряти операції на контрольованих даних та автоматично прибирати їх після завершення.

Нижче самодостатній приклад для окремого `test_json_storage.py`. Перевірка повного циклу запису й читання також охоплює взаємодію з файловою системою, тому має характер невеликого інтеграційного тесту.

```python
import json
import tempfile
import unittest
from pathlib import Path


def save_data(path, data):
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)


def load_data(path):
    with open(path, encoding="utf-8") as file:
        return json.load(file)


class TestJsonStorage(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.path = Path(self.directory.name) / "data.json"

    def test_round_trip(self):
        expected = {"name": "Іван", "age": 33, "children": []}
        save_data(self.path, expected)
        actual = load_data(self.path)
        self.assertEqual(actual, expected)

    def test_missing_file(self):
        with self.assertRaises(FileNotFoundError):
            load_data(self.path)

    def test_invalid_json(self):
        self.path.write_text('{"age": }', encoding="utf-8")
        with self.assertRaises(json.JSONDecodeError):
            load_data(self.path)


if __name__ == "__main__":
    unittest.main()
```

`addCleanup()` реєструє очищення ресурсу після тесту; зареєстровані дії виконуються навіть тоді, коли подальша частина `setUp()` завершилася помилкою. `TemporaryDirectory.cleanup()` видаляє тимчасову папку разом із створеними в ній файлами.

## 21. Типові помилки

- Відкривати важливий наявний файл у `w`, коли потрібно лише дописати дані.
- Вважати, що відносний шлях завжди відраховується від розташування скрипту.
- Забувати кодування та плутати `str` із `bytes`.
- Не закривати файл або очікувати, що `write()` сам додає `\n`.
- Читати вдруге з кінця файлу без повторного відкриття чи `seek(0)`.
- Плутати `load` з `loads`, `dump` з `dumps`.
- Вважати, що результат `json.loads()` завжди є словником.
- Записувати кілька JSON-документів поспіль у звичайний `.json`-файл.
- Очікувати, що JSON автоматично збереже кортеж, множину або об’єкт власного класу.
- Перевіряти лише виведення `print()` без автоматичного порівняння.
- Плутати рівність `==` з тотожністю `is` та `assertEqual` з `assertIs`.
- Забувати префікс `test_`, успадкування від `TestCase` або імпорт потрібної функції.
- Робити тести залежними від порядку виконання чи залишати дані між тестами.

## 22. Практика

Це додаткові вправи до конспекту:

- [ ] Створити текстовий файл, записати три рядки, дописати четвертий і прочитати результат циклом.
- [ ] Порівняти поведінку `r`, `w`, `a`, `x` на окремому навчальному файлі.
- [ ] Підрахувати кількість рядків і слів у UTF-8-файлі.
- [ ] Зберегти список студентів у JSON із `ensure_ascii=False` та `indent=2`.
- [ ] Прочитати список студентів, змінити дані одного студента й записати оновлений документ.
- [ ] Написати тести для додавання й ділення: додатні, від’ємні числа, нуль і ділення на нуль.
- [ ] Протестувати відсутній JSON-файл, некоректний JSON і успішне збереження даних у тимчасовій папці.

## 23. Питання для самоперевірки

1. Чому файл потрібно закривати і як у цьому допомагає `with`?
2. Чим відрізняються `w`, `a`, `x` та `r+`?
3. Звідки обчислюється відносний шлях?
4. Що повертають `read()`, `readline()` і `readlines()`?
5. Чому повторний `read()` може повернути порожній рядок?
6. Чим відрізняються текстовий і двійковий режими?
7. Чи додає `writelines()` символи нового рядка?
8. Для чого потрібні `tell()` та `seek()`?
9. Чим JSON відрізняється від літерала словника Python?
10. Яка різниця між `load` / `loads` та `dump` / `dumps`?
11. На який тип перетвориться кортеж після запису в JSON і читання назад?
12. Що контролюють `ensure_ascii`, `indent` і `encoding`?
13. Як оновити JSON-файл і чому для цього не підходить просте дописування?
14. Які три основні кроки модульного тесту?
15. Чим відрізняються `assertEqual`, `assertIs` і `assertAlmostEqual`?
16. Як перевірити очікуваний виняток?
17. Коли запускаються `setUp()`, `tearDown()` і дії `addCleanup()`?
18. Чому `Ran 0 tests` не підтверджує правильності коду?
