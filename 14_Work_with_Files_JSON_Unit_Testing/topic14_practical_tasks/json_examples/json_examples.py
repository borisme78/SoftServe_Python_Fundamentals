##########################################
import json

# JSON-рядок (тип str) з інформацією про людину
x = '{"name":"Liubov", "age":25, "city":"Lviv"}'

# Перетворення JSON-рядка у Python-об'єкт (словник)
y = json.loads(x)

print("x", type(x))           # тип даних до декодування
print("y", type(y))           # тип даних після декодування

print("Data from JSON: ", y)  # вивід Python-словника
print("Age: ", y["age"], "City", y["city"])  # звернення до полів словника

########################################

import json
from pprint import pprint

# Читання JSON-даних з файлу та перетворення у Python-структуру
def load_json_file():
    with open("data_file.json", "r") as read_file:
        data = json.load(read_file)
    return data


data = load_json_file()

print(type(data))                        # тип об'єкта, отриманого з JSON-файлу
print("Data from File(JSON): ", data)    # вивід словника, завантаженого з файлу
pprint(data)                              # красивий друк вкладених структур
print("orderID:------ ", data["orderID"])  # доступ до конкретного поля всередині словника

######################################

import json

# Python-словник для кодування у JSON
x = {
    "name":"Liubov",
    "age":25,
    "city":"Lviv"
}

# Перетворення Python-об'єкта у JSON-рядок
y = json.dumps(x)
print("x:", type(x))            # тип даних до кодування
print("Data from JSON---y: ", y)  # JSON-рядок після кодування
print(type(y))                    # тип даних після json.dumps

######################################

import json

# Python-об'єкт зі вкладеним списком дітей
data = {
    "name":"Liubov",
    "age":35,
    "city":"Lviv",
    "children": [
        {
            "name": "Maksym",
            "age": 6
        }
    ]
}

# Запис JSON-структури у файл з відступом для читабельності
with open("vvvcreate_data_file_indent.json", "w") as write_file:
    json.dump(data, write_file, indent=4)

# Якщо потрібно записати без форматування, можна використати json.dump(data, write_file)
###########################################


