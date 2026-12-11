# SoftServe Python Fundamentals

Навчальний репозиторій курсу **Python Fundamentals від SoftServe**: конспекти українською, практичні завдання та приклади коду. Матеріали охоплюють основи Python, роботу з колекціями й функціями, ООП, графічні інтерфейси, вебпрограмування, файли, JSON і модульне тестування.

## Теми курсу

Кожна пронумерована папка відповідає окремій темі. Посилання в назві відкриває папку з матеріалами, а в останньому стовпці — конспект.

| № | Тема | Основний зміст | Конспект |
| --- | --- | --- | --- |
| 01 | [Вступ до програмування на Python](01_Introduction_to_Programing_with_Python/) | Перші програми, змінні, введення та виведення, арифметика | [notes.md](01_Introduction_to_Programing_with_Python/notes.md) |
| 02 | [Вбудовані типи даних](02_Built-in_Data_Types/) | Числа, рядки та перетворення типів | [notes.md](02_Built-in_Data_Types/notes.md) |
| 03 | [Умови та керування виконанням](03_Control_Flow_and_Conditionals/) | Логічні вирази, порівняння, `if`, `elif`, `else` | [notes.md](03_Control_Flow_and_Conditionals/notes.md) |
| 04 | [Цикли](04_Loops/) | `for`, `while`, `range`, `break`, `continue` | [notes.md](04_Loops/notes.md) |
| 05 | [Колекції](05_Collections/) | Списки, кортежі, словники та множини | [notes.md](05_Collections/notes.md) |
| 06 | [Git і системи контролю версій](06_Git%20_Version_Control_Systems/) | Репозиторії, коміти, гілки та робота зі змінами | [notes.md](06_Git%20_Version_Control_Systems/notes.md) |
| 07 | [Функції](07_Functions/) | Параметри, аргументи, повернення результату та область видимості | [notes.md](07_Functions/notes.md) |
| 08 | [Модулі та пакети](08_Modules_and_Packages/) | Імпорт, власні модулі та організація коду в пакети | [notes.md](08_Modules_and_Packages/notes.md) |
| 09 | [GUI та Pygame](09_GUI_PyGame/) | Графічні інтерфейси, ігрові приклади та застосунок погоди | [note.md](09_GUI_PyGame/note.md) |
| 10 | [ООП: класи, об’єкти, успадкування](10_OOP_Classes_and_Objects_Inheritance/) | Атрибути, методи та взаємодія класів | [note.md](10_OOP_Classes_and_Objects_Inheritance/note.md) |
| 11 | [Винятки та їх обробка](11_Exceptions_Handling_Exceptions/) | `try`, `except`, `else`, `finally`, `raise` | [note.md](11_Exceptions_Handling_Exceptions/note.md) |
| 12 | [Мережі, вебпрограмування та Flask](12_Networking_Web_Programming_Flask/) | HTTP, маршрути, шаблони, форми, SQLite та CRUD-блог | [node.md](12_Networking_Web_Programming_Flask/node.md) |
| 13 | [Декоратори та генератори](13_Decorators_and_Generators/) | Ітератори, `yield`, функції вищого порядку та декоратори | [notes.md](13_Decorators_and_Generators/notes.md) |
| 14 | [Файли, JSON і модульне тестування](14_Work_with_Files_JSON_Unit_Testing/) | Читання й запис файлів, серіалізація та `unittest` | [notes.md](14_Work_with_Files_JSON_Unit_Testing/notes.md) |

Додаткова тема — [робота з базами даних і SQLAlchemy](Additional_Topic_Work_with_Database_SQLAlchemy/notes.md). У папці також є [завдання Linguist](Additional_Topic_Work_with_Database_SQLAlchemy/task.md) для застосунку з навчальними картками; його реалізація ще запланована.

## Як користуватися матеріалами

1. Відкрити конспект потрібної теми.
2. Переглянути приклади та умови практичних завдань у відповідній папці.
3. Запустити потрібний `.py`-файл і перевірити результат.
4. Виконати вправи та відповісти на питання для самоперевірки, якщо вони є в конспекті.

Файли `notes.md`, `note.md` і `node.md` містять теоретичні матеріали. Практика розміщена у файлах на кшталт `*_practical_tasks.py`, `tasks*.py` та в окремих папках застосунків. Деякі скрипти містять кілька вправ і послідовно запитують дані через `input()`.

## Підготовка середовища

Потрібен **Python 3**. Для встановлення сторонніх бібліотек використовуйте окреме віртуальне середовище.

Із кореня репозиторію на macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

На Windows у PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Після активації середовища команди нижче використовують `python`. Для виходу із середовища виконайте `deactivate`.

Більшість базових вправ використовують стандартну бібліотеку. Для окремих завдань потрібні додаткові пакети:

| Матеріали | Залежності |
| --- | --- |
| Ігрові приклади теми 09 | `pygame` |
| Застосунок погоди теми 09 | `pyowm`, доступ до OpenWeather та налаштування API-ключа; GUI використовує `tkinter` |
| Етапи Flask-блогу теми 12 | Власний `requirements.txt` у папці кожного етапу |

Наприклад, для ігрових завдань:

```bash
python -m pip install pygame
```

## Запуск практичних завдань

Команди виконуються з кореня репозиторію, якщо не вказано перехід до іншої папки.

Перша практична робота:

```bash
python 01_Introduction_to_Programing_with_Python/01_1_practical_tasks.py
```

Приклад роботи з власними модулями:

```bash
python 08_Modules_and_Packages/08_1_practical_tasks.py
```

Для скриптів із відносними шляхами до вхідних файлів спочатку перейдіть до папки прикладу. Потрібні файли та порядок підготовки описані в локальних README або коментарях у коді.

## Flask-блог

У темі 12 розміщено **TravelBlog** у восьми послідовних варіантах: від `Hello World!` до CRUD-застосунку з Flask-SQLAlchemy. Кожен етап має власні файли та залежності.

Опис етапів, команди запуску й маршрути застосунку: [README теми 12](12_Networking_Web_Programming_Flask/README.md).

## Файли, JSON і тести

[Практична частина теми 14](14_Work_with_Files_JSON_Unit_Testing/topic14_practical_tasks/README.md) містить приклади файлових операцій, JSON, сортування автомобілів і тестування функцій.

Запуск чотирьох тестів калькулятора з кореня репозиторію:

```bash
python -B -m unittest discover -s 14_Work_with_Files_JSON_Unit_Testing/topic14_practical_tasks/calculator_testing -v
```

Запуск навчальних тестів для правильної та помилкової реалізацій функцій:

```bash
python -B -m unittest discover -s 14_Work_with_Files_JSON_Unit_Testing/topic14_practical_tasks/unit_testing -p 'utest_*.py' -v
```

У другому наборі передбачені невдалі тести для `functions_with_errors.py`: вони демонструють, як тестування виявляє помилки реалізації.
