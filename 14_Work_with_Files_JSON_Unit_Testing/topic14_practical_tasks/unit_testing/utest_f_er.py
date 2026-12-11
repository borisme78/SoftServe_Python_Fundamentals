"""Практичне завдання: модульне тестування за допомогою unittest.

Умова:
Надано два модулі functions.py та functions_with_errors.py з однаковими
функціями greeting_by_name, get_symbol_position та merge. Другий модуль
містить помилки в реалізації цих функцій.

Створіть окремий модуль із тестами на unittest. Покрийте всі варіанти
повернення функцій і перевірте обидва модулі однаковими тестами.
Очікування визначайте за правильною реалізацією functions.py.

Очікувана поведінка:
- greeting_by_name(name) повертає привітання "Hello <name>!".
- get_symbol_position(text, symbol) повертає позицію першого входження
  символу, починаючи з 1, або "Not found", якщо символ відсутній.
  Якщо довжина symbol більша за 1, повертає
  "Error! Symbol can be string with only one letter".
  Порожній symbol у наданій правильній реалізації повертає 1.
- merge(dict1, dict2) повертає новий об'єднаний словник. Для спільних ключів
  перевагу мають значення другого словника. Вхідні словники не змінюються.

Перевірте також порожні значення, повторні символи, регістр і українські
літери. Тести для functions.py мають проходити, а тести для
functions_with_errors.py мають виявляти помилки всіх трьох функцій.

Запуск із цієї папки: python3 -B utest_f_er.py
"""

import unittest
import functions as func
import functions_with_errors as fun


class FunctionTests:
    """Однакові очікування для обох реалізацій."""

    def test_greeting_by_name(self):
        self.assertEqual(self.module.greeting_by_name("Igor"), "Hello Igor!")

    def test_greeting_with_empty_name(self):
        self.assertEqual(self.module.greeting_by_name(""), "Hello !")

    def test_greeting_with_unicode_name(self):
        self.assertEqual(self.module.greeting_by_name("Борис"), "Hello Борис!")

    def test_symbol_at_first_position(self):
        self.assertEqual(self.module.get_symbol_position("abc", "a"), 1)

    def test_symbol_at_middle_position(self):
        self.assertEqual(self.module.get_symbol_position("abc", "b"), 2)

    def test_symbol_at_last_position(self):
        self.assertEqual(self.module.get_symbol_position("abc", "c"), 3)

    def test_repeated_symbol_returns_first_position(self):
        self.assertEqual(self.module.get_symbol_position("banana", "a"), 2)

    def test_get_symbol_position(self):
        self.assertEqual(self.module.get_symbol_position("add", "c"), "Not found")

    def test_symbol_in_empty_text(self):
        self.assertEqual(self.module.get_symbol_position("", "a"), "Not found")

    def test_symbol_is_case_sensitive(self):
        self.assertEqual(self.module.get_symbol_position("abc", "A"), "Not found")

    def test_symbol_with_multiple_letters(self):
        for text in ("abc", "xyz", ""):
            with self.subTest(text=text):
                self.assertEqual(
                    self.module.get_symbol_position(text, "ab"),
                    "Error! Symbol can be string with only one letter",
                )

    def test_empty_symbol(self):
        # Надана правильна реалізація приймає порожній символ.
        for text in ("abc", ""):
            with self.subTest(text=text):
                self.assertEqual(self.module.get_symbol_position(text, ""), 1)

    def test_unicode_symbol(self):
        self.assertEqual(self.module.get_symbol_position("привіт", "і"), 5)

    def test_merge_different_keys(self):
        self.assertEqual(
            self.module.merge({"age": 25}, {"name": "Igor"}),
            {"age": 25, "name": "Igor"},
        )

    def test_merge(self):
        self.assertEqual(
            self.module.merge({"age": 25}, {"age": 30, "name": "Igor"}),
            {"age": 30, "name": "Igor"},
        )

    def test_merge_empty_dictionaries(self):
        self.assertEqual(self.module.merge({}, {}), {})

    def test_merge_empty_first_dictionary(self):
        self.assertEqual(self.module.merge({}, {"age": 25}), {"age": 25})

    def test_merge_empty_second_dictionary(self):
        self.assertEqual(self.module.merge({"age": 25}, {}), {"age": 25})

    def test_merge_does_not_change_inputs(self):
        first = {"age": 25}
        second = {"age": 30, "name": "Igor"}
        self.module.merge(first, second)
        self.assertEqual(first, {"age": 25})
        self.assertEqual(second, {"age": 30, "name": "Igor"})

    def test_merge_returns_new_dictionary(self):
        first = {"age": 25}
        second = {"name": "Igor"}
        result = self.module.merge(first, second)
        self.assertIsNot(result, first)
        self.assertIsNot(result, second)


class Func(FunctionTests, unittest.TestCase):
    module = func


class FuncwithErrors(FunctionTests, unittest.TestCase):
    module = fun


if __name__ == "__main__":
    unittest.main(verbosity=2)
