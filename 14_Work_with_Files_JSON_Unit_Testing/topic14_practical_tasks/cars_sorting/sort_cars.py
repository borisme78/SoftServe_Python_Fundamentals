"""Практичне завдання: сортування автомобілів із JSON-файлів.

Умова:
У файлі cars.json записано масив автомобілів із полями model та max_speed.
У файлі cars2.json записано один автомобіль як об'єкт із такими ж полями.
Прочитайте обидва файли, об'єднайте всі автомобілі в один масив,
відсортуйте його за max_speed за зростанням і запишіть у result.json.

Приклад вхідних даних:
cars.json:
[
    {"model": "Volkswagen Amarok 2.0", "max_speed": 179},
    {"model": "random_model", "max_speed": 163}
]
cars2.json:
{"model": "random_model", "max_speed": 91}

Очікуваний вміст result.json:
[
    {"model": "random_model", "max_speed": 91},
    {"model": "random_model", "max_speed": 163},
    {"model": "Volkswagen Amarok 2.0", "max_speed": 179}
]

Запускати з папки cars_sorting: python3 sort_cars.py
"""

import json

with open("cars.json", "r") as file_cars:
    data_1 = json.load(file_cars)

with open("cars2.json", "r") as file_cars2:
    data_2 = json.load(file_cars2)

sum_data = data_1 + [data_2]

sorted_data = sorted(sum_data, key=lambda x: x["max_speed"], reverse=False)

with open("result.json", "w") as result_file:
    json.dump(sorted_data, result_file)
