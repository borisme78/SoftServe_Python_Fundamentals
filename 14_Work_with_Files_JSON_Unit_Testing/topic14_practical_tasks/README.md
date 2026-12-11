# Тема 14: файли, JSON та модульне тестування

Навчальні приклади й практичні завдання на Python. Використовуються лише
стандартні бібліотеки; додаткові пакети встановлювати не потрібно.

## Вміст

| Папка | Що всередині |
| --- | --- |
| [file_io](file_io/README.md) | Читання, запис і дописування текстових файлів, робота з CSV. |
| [json_examples](json_examples/README.md) | Перетворення між JSON та Python, читання й запис JSON-файлів. |
| [calculator_testing](calculator_testing/README.md) | Калькулятор і чотири тести на `unittest`. |
| [unit_testing](unit_testing/README.md) | Однакові тести для правильної та помилкової реалізацій трьох функцій. |
| [cars_sorting](cars_sorting/README.md) | Об'єднання автомобілів із двох JSON-файлів і сортування за швидкістю. |

## Запуск

Команди нижче виконуються з кореня проєкту.

Тести калькулятора:

```bash
python3 -B -m unittest discover -s topic14/calculator_testing -v
```

Тести обох реалізацій функцій:

```bash
python3 -B -m unittest discover -s topic14/unit_testing -p "utest_*.py" -v
```

У другому завданні очікуються невдалі тести для `functions_with_errors.py`:
саме так тести демонструють помилки реалізації.

Сортування автомобілів:

```bash
cd topic14/cars_sorting
python3 -B sort_cars.py
```

Прикладам із `file_io` та `json_examples` потрібні окремі вхідні файли.
Їх перелік і підготовку описано в README відповідних папок.
