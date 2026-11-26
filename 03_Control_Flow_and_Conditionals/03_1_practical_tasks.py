# Task 1. Перевірка подільності на 5
# Перевіряємо, чи дорівнює нулю остача від ділення числа на 5
number = int(input("Введіть ціле число: "))

if number % 5 == 0:
    print("Результат:", True)
else:
    print("Результат:", False)


# Task 2. Маскування номера картки
# Приховуємо перші 12 цифр; для рядка, коротшого за 16 символів, повертаємо Invalid card
card = input("Введіть 16 цифр номера картки: ")
card_str = str(card)
masked_card = "*" * 12 + card_str[12:]
card_lent = len(card_str)

if card_lent < 16:
    card = "Invalid card"
else:
    card = masked_card

print("Результат:", card)


# Task 3. Перевірка чисел та їх суми на рівність 10
# Повертаємо True, якщо хоча б одне число або сума двох чисел дорівнює 10
num1 = int(input("Введіть перше ціле число: "))
num2 = int(input("Введіть друге ціле число: "))

if num1 == 10 or num2 == 10:
    print("Результат:", True)

elif num1 + num2 == 10:
    print("Результат:", True)

else:
    print("Результат:", False)


# Task 4. Перевірка додатного цілого числа
# Перетворюємо рядок із цифр на число, якщо воно більше нуля; інакше повертаємо Not a number
st = input("Введіть додатне ціле число: ")

if st.isdigit() and int(st) > 0:
    print("Результат:", int(st))
else:
    print("Результат:", "Not a number")


# Task 5. Перетворення числа на недодатне
# Змінюємо знак додатного числа, а нуль і від’ємні числа повертаємо без змін
number = int(input("Введіть ціле число: "))

if number <= 0:
    print("Результат:", number)
else:
    print("Результат:", number * (-1))


# Task 6. Порівняння кількості літер x та o
# Порівнюємо кількість x та o без урахування регістру; якщо обох немає, результат True
word = input("Введіть текст для підрахунку літер x та o: ")
word_small = word.lower()

count_x = word_small.count("x")
count_o = word_small.count("o")

if count_x == count_o:
    print("Результат:", True)
elif count_x != count_o:
    print("Результат:", False)
else:
    print("Результат:", True)


# Task 7. Повторення перших двох літер слова
# Двічі повторюємо початок слова перед повним словом; для слова, коротшого за дві літери, повертаємо oh...
word = input("Введіть слово щонайменше з двох літер: ")
first_two_letters = word[0:2]
word_length = len(word)
if word_length < 2:
    print("Результат:", "oh...")
else:
    print("Результат:", f"{first_two_letters}...{first_two_letters}...{word}?")


# Task 8. Перевірка, чи сума чисел менша за 100
# Додаємо два цілих числа та перевіряємо, чи їхня сума строго менша за 100
num1 = int(input("Введіть перше ціле число: "))
num2 = int(input("Введіть друге ціле число: "))

sum = num1 + num2
bool_t_or_f = True

if sum < 100:
    print("Результат:", bool_t_or_f)
else:
    bool_t_or_f = False
    print("Результат:", bool_t_or_f)


# Task 9. Перевірка рівності n та k у степені k
# Підносимо k до степеня k та порівнюємо отримане значення з n
n = int(input("Введіть ціле число n: "))
k = int(input("Введіть ціле число k: "))
degree = k ** k
bool_t_or_f = True

if degree == n:
    print("Результат:", bool_t_or_f)
else:
    bool_t_or_f = False
    print("Результат:", bool_t_or_f)
