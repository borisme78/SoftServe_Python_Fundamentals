# ADDITIONAL TOPIC — Work with DataBase. SQL Alchemy

## 1. База даних, СУБД і SQL

**База даних (database)** — організоване сховище даних. **Система управління базами даних (СУБД, DBMS)** — програма, яка дозволяє створювати це сховище, виконувати запити, контролювати цілісність даних і керувати доступом.

У **реляційній базі даних** інформація зберігається в таблицях:

- **Таблиця (table)** описує сутності одного типу, наприклад користувачів або товари.
- **Рядок (row, record)** — окремий запис.
- **Стовпець (column, field)** — властивість запису з визначеним типом даних.
- **Схема (schema)** описує структуру таблиць, обмеження та зв’язки.

**SQL (Structured Query Language)** — мова для роботи з реляційними базами даних. За допомогою SQL можна створювати таблиці, додавати й змінювати записи та отримувати потрібні дані.

| СУБД | Особливості |
| --- | --- |
| SQLite | Вбудовується в застосунок; база може зберігатися в одному файлі; окремий сервер не потрібен |
| PostgreSQL | Серверна СУБД для застосунків із багатьма підключеннями та складними запитами |
| MySQL | Серверна СУБД, яку часто використовують у вебзастосунках |

Нижче SQL-приклади орієнтовані на **SQLite**, а Python-приклади — на **SQLAlchemy 2.0**. SQL-блоки до розділу про Python можна виконувати послідовно в одній навчальній базі.

## 2. Ключі, зв’язки та обмеження

**Первинний ключ (`PRIMARY KEY`)** однозначно визначає рядок таблиці. Він може складатися з одного або кількох стовпців. Наприклад, користувача зручно знаходити за `id`, оскільки імена можуть повторюватися.

**Зовнішній ключ (`FOREIGN KEY`)** посилається на ключ іншої або тієї самої таблиці. Наприклад, `orders.product_id` посилається на `products.id`.

Основні зв’язки:

- **Один до одного:** користувач і його профіль; зазвичай зовнішній ключ додатково має обмеження `UNIQUE`.
- **Один до багатьох:** один товар може зустрічатися в багатьох замовленнях.
- **Багато до багатьох:** студенти й курси; потрібна проміжна таблиця зі зовнішніми ключами.

| Обмеження | Призначення |
| --- | --- |
| `PRIMARY KEY` | Ідентифікація запису |
| `FOREIGN KEY` | Посилальна цілісність між таблицями |
| `NOT NULL` | Заборона відсутнього значення |
| `UNIQUE` | Заборона повторів значень за правилами СУБД |
| `CHECK` | Перевірка умови, наприклад `age >= 0` |
| `DEFAULT` | Значення, яке використовується, якщо поле пропущене під час вставлення |

Оголошення зовнішнього ключа не виконує JOIN автоматично: зв’язування таблиць у запиті задається окремо.

## 3. Типи даних і створення таблиці

Поширені типи: `INTEGER` — цілі числа, `REAL` — числа з рухомою крапкою, `TEXT` / `VARCHAR` — текст, `BOOLEAN` — логічні значення, `DATE` / `DATETIME` — дати й час. Конкретні типи та правила їх перевірки залежать від СУБД. SQLite має гнучку систему типів і не зберігає дати в окремому спеціальному типі.

```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    age INTEGER CHECK (age >= 0),
    role TEXT NOT NULL DEFAULT 'user'
);
```

У SQLite стовпець, оголошений саме як `INTEGER PRIMARY KEY`, може автоматично отримувати числовий ID. `AUTOINCREMENT` потрібен для додаткової гарантії, що автоматично згенеровані ID раніше видалених рядків не використовуватимуться повторно.

Рядкові значення в SQL записують в одинарних лапках: `'user'`. Команди завершують крапкою з комою.

## 4. CRUD і групи SQL-команд

**CRUD** — чотири основні операції із записами:

| Операція | Значення | SQL |
| --- | --- | --- |
| Create | Додати запис | `INSERT` |
| Read | Прочитати записи | `SELECT` |
| Update | Змінити записи | `UPDATE` |
| Delete | Видалити записи | `DELETE` |

Створення таблиці командою `CREATE TABLE` і створення запису командою `INSERT` — різні дії.

- **DDL** змінює структуру: `CREATE`, `ALTER`, `DROP`.
- **DML** змінює дані: `INSERT`, `UPDATE`, `DELETE`.
- `SELECT` виконує вибірку; у навчальних класифікаціях його також виділяють у **DQL**.
- **TCL** керує транзакціями: `COMMIT`, `ROLLBACK`, `SAVEPOINT`.

## 5. INSERT — додавання записів

```sql
INSERT INTO users (name, age, role)
VALUES
    ('Vasyl', 27, 'user'),
    ('Ihor', 32, 'admin'),
    ('Dmytro', 25, 'user'),
    ('Ivan', 29, 'admin'),
    ('Yevgen', 35, 'user');
```

Назви стовпців допомагають явно визначити, куди потрапить кожне значення. `id` пропущено, тому SQLite призначить його автоматично.

`INSERT INTO ... SELECT ...` дозволяє додавати рядки на основі результату іншого запиту, якщо кількість і типи вибраних стовпців відповідають цільовим.

## 6. SELECT — читання даних

```sql
SELECT * FROM users;

SELECT name, role
FROM users;

SELECT name, age
FROM users
WHERE id = 2;
```

`*` означає всі стовпці. Для конкретного завдання краще явно обирати потрібні поля. Результат `SELECT` — набір рядків (**result set**), який може бути порожнім.

Без `ORDER BY` порядок рядків не гарантований.

## 7. WHERE, порівняння, AND, OR і NOT

`WHERE` залишає рядки, для яких умова істинна.

```sql
SELECT name, age, role
FROM users
WHERE age < 30 AND role = 'user';

SELECT name, age, role
FROM users
WHERE (age < 30 OR role = 'user') AND NOT role = 'admin';

SELECT name, age
FROM users
WHERE age BETWEEN 25 AND 30;

SELECT name, role
FROM users
WHERE role IN ('admin', 'user');
```

Оператори порівняння: `=`, `<>`, `!=`, `<`, `>`, `<=`, `>=`. Для переносимих SQL-запитів нерівність часто записують як `<>`.

`BETWEEN` включає обидві межі. `IN` перевіряє належність до набору значень. `AND` має вищий пріоритет за `OR`; дужки роблять складні умови зрозумілішими.

## 8. LIKE — пошук за шаблоном

| Символ | Значення | Приклад |
| --- | --- | --- |
| `%` | Нуль або більше символів | `'Iv%'` — починається з `Iv` |
| `_` | Рівно один символ | `'_hor'` — будь-який перший символ, далі `hor` |

```sql
SELECT name FROM users WHERE name LIKE 'Iv%';
SELECT name FROM users WHERE name LIKE '%my%';
SELECT name FROM users WHERE name LIKE '_hor';
```

Чутливість до регістру залежить від СУБД і налаштувань порівняння. Для точної рівності без шаблону використовуйте `=`.

## 9. NULL — відсутнє значення

`NULL` означає відсутнє або невідоме значення. Це не нуль, не порожній рядок і не пробіл.

```sql
SELECT name FROM users WHERE age IS NULL;
SELECT name FROM users WHERE age IS NOT NULL;
```

Порівняння `age = NULL` не перевіряє відсутність значення: потрібні `IS NULL` або `IS NOT NULL`. Звичайні порівняння з `NULL` дають невідомий результат, а `WHERE` пропускає лише істинні умови.

## 10. ORDER BY і обмеження кількості рядків

```sql
SELECT name, age, role
FROM users
WHERE role = 'user'
ORDER BY age DESC, name ASC, id ASC
LIMIT 2;
```

- `ASC` — за зростанням; це стандартний напрям сортування.
- `DESC` — за спаданням.
- Наступні поля визначають порядок за однакових значень попередніх.
- `LIMIT 2` повертає щонайбільше два рядки.

У SQLite та PostgreSQL можна використати `LIMIT ... OFFSET ...`. У SQL Server є `TOP`. Синтаксис обмеження результатів залежить від СУБД; `TOP` у SQLite не використовується.

## 11. DISTINCT і псевдоніми AS

```sql
SELECT DISTINCT role
FROM users;

SELECT u.name AS user_name, u.age AS user_age
FROM users AS u;
```

`DISTINCT` прибирає повтори комбінацій усіх вибраних стовпців. Якщо вибрати `name, role`, унікальність визначатиметься парою значень.

`AS` задає псевдонім стовпцю або таблиці в межах запиту, не перейменовуючи їх у базі.

## 12. Агрегатні функції, GROUP BY і HAVING

| Функція | Результат |
| --- | --- |
| `COUNT(*)` | Кількість рядків |
| `COUNT(column)` | Кількість значень стовпця, які не є `NULL` |
| `SUM(column)` | Сума |
| `AVG(column)` | Середнє значення |
| `MIN(column)` | Мінімум |
| `MAX(column)` | Максимум |

Крім `COUNT(*)`, наведені агрегати не враховують `NULL` у своєму аргументі.

```sql
SELECT MIN(age) AS youngest, MAX(age) AS oldest, AVG(age) AS average_age
FROM users;

SELECT role, COUNT(*) AS user_count
FROM users
GROUP BY role
HAVING COUNT(*) > 2
ORDER BY user_count DESC;
```

Для початкових даних другий запит поверне роль `user` і кількість `3`.

**`WHERE` фільтрує рядки до групування, `HAVING` — групи після нього.** Якщо у вибірці є агрегати, інші вибрані поля зазвичай мають входити до `GROUP BY`.

Порядок запису частин запиту:

```text
SELECT → FROM / JOIN → WHERE → GROUP BY → HAVING → ORDER BY → LIMIT
```

Це порядок синтаксису; він не означає, що СУБД фізично виконує операції саме так.

## 13. Підзапити

**Підзапит (subquery)** — запит усередині іншого запиту. Його можна використовувати, зокрема, у `WHERE`, `FROM` або списку вибірки.

```sql
SELECT name, age
FROM users
WHERE age > (SELECT AVG(age) FROM users);

SELECT name, role
FROM users
WHERE role IN (
    SELECT role
    FROM users
    GROUP BY role
    HAVING COUNT(*) > 2
);
```

У першому прикладі підзапит повертає одне значення — середній вік. У другому `IN` порівнює роль із набором результатів. Для `IN` з одним порівнюваним полем підзапит має повертати один стовпець.

## 14. UNION і UNION ALL

```sql
SELECT name FROM users WHERE role = 'admin'
UNION
SELECT name FROM users WHERE age < 30;

SELECT name FROM users WHERE role = 'admin'
UNION ALL
SELECT name FROM users WHERE age < 30;
```

`UNION` об’єднує рядки результатів і прибирає дублікати. `UNION ALL` зберігає всі рядки, включно з повтореннями. Частини запиту повинні повертати однакову кількість стовпців із сумісними типами у відповідних позиціях.

`UNION` додає рядки одного результату до іншого. `JOIN` поєднує стовпці рядків із різних таблиць за умовою.

## 15. Таблиці для прикладів JOIN

Створимо товари та замовлення. Ціна в цьому навчальному прикладі — ціле число гривень. У застосунках із копійками можна зберігати ціну цілим числом найменших грошових одиниць.

```sql
PRAGMA foreign_keys = ON;

CREATE TABLE products (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    price INTEGER NOT NULL CHECK (price >= 0)
);

CREATE TABLE orders (
    id INTEGER PRIMARY KEY,
    customer_name TEXT NOT NULL,
    product_id INTEGER REFERENCES products(id),
    amount INTEGER NOT NULL CHECK (amount > 0)
);

INSERT INTO products (id, name, price)
VALUES (1, 'Toaster', 1200), (2, 'Telephone', 20000), (3, 'Spaghetti', 60);

INSERT INTO orders (customer_name, product_id, amount)
VALUES
    ('ElectronicMarket', 1, 2),
    ('ElectronicMarket', 2, 1),
    ('ElectronicShop', 1, 3),
    ('ProductMarket', NULL, 1);
```

`PRAGMA foreign_keys = ON` вмикає перевірку зовнішніх ключів для поточного підключення SQLite. `NULL` у `product_id` тут дозволений, тому останнє замовлення ще не прив’язане до товару.

## 16. INNER JOIN, LEFT JOIN, RIGHT JOIN і FULL JOIN

| Тип | Які рядки потрапляють у результат |
| --- | --- |
| `INNER JOIN` | Лише пари, для яких умова з’єднання істинна |
| `LEFT JOIN` | Усі рядки лівої таблиці та відповідні рядки правої |
| `RIGHT JOIN` | Усі рядки правої таблиці та відповідні рядки лівої |
| `FULL OUTER JOIN` | Відповідні пари та рядки без відповідника з обох таблиць |

За відсутності відповідника зовнішнє з’єднання заповнює стовпці іншої таблиці значеннями `NULL`. Один рядок може мати кілька відповідників, тому JOIN може збільшити кількість рядків результату.

```sql
-- Замовлення, які мають товар.
SELECT o.customer_name, p.name AS product_name, o.amount
FROM orders AS o
INNER JOIN products AS p ON o.product_id = p.id;

-- Усі замовлення, включно з тими, для яких товар ще не обрано.
SELECT o.customer_name, p.name AS product_name, o.amount
FROM orders AS o
LEFT JOIN products AS p ON o.product_id = p.id;

-- Товари, які ще ніхто не замовляв.
SELECT p.name
FROM products AS p
LEFT JOIN orders AS o ON p.id = o.product_id
WHERE o.id IS NULL;
```

Останній запит поверне `Spaghetti`. `RIGHT JOIN` можна виразити через `LEFT JOIN`, помінявши таблиці місцями. Підтримка `RIGHT JOIN` і `FULL OUTER JOIN` залежить від СУБД та її версії.

У `LEFT JOIN` умова для правої таблиці у `WHERE`, наприклад `WHERE p.price > 100`, відкине рядки без товару. Щоб зберегти всі ліві рядки й обмежити лише їхні відповідники, таку умову додають до `ON`.

## 17. Агрегація після JOIN

```sql
-- Загальна кількість одиниць кожного замовленого товару.
SELECT p.id, p.name, SUM(o.amount) AS total_amount
FROM products AS p
INNER JOIN orders AS o ON o.product_id = p.id
GROUP BY p.id, p.name;

-- Сума замовлень кожного покупця для записів із визначеним товаром.
SELECT o.customer_name, SUM(o.amount * p.price) AS total_price
FROM orders AS o
INNER JOIN products AS p ON o.product_id = p.id
GROUP BY o.customer_name;
```

Для `ElectronicMarket` загальна сума становить `22400`, для `ElectronicShop` — `3600`. Якщо потрібна сума по групі, слід використовувати `SUM(...)`: сам вираз `amount * price` обчислює вартість окремого рядка.

## 18. UPDATE, DELETE і DROP TABLE

```sql
UPDATE users
SET role = 'admin'
WHERE id = 3;

DELETE FROM users
WHERE id = 5;
```

Перед зміною даних корисно виконати `SELECT` із тією самою умовою й перевірити вибрані рядки.

| Команда | Що змінює |
| --- | --- |
| `UPDATE users SET ... WHERE ...` | Значення у вибраних записах |
| `DELETE FROM users WHERE ...` | Видаляє вибрані записи, залишає таблицю |
| `DELETE FROM users` | Видаляє всі записи, залишає таблицю |
| `DROP TABLE users` | Видаляє саму таблицю разом із даними |

**Без `WHERE` команди `UPDATE` і `DELETE` охоплюють усі рядки таблиці.** `DROP TABLE` не є звичайною CRUD-операцією видалення запису.

## 19. Транзакції

**Транзакція** об’єднує операції в одне ціле. Наприклад, списання коштів із одного рахунку та зарахування на інший мають підтвердитися разом або бути скасовані разом.

- `COMMIT` підтверджує зміни.
- `ROLLBACK` скасовує непідтверджені зміни поточної транзакції.
- Після успішного `COMMIT` звичайний `ROLLBACK` уже не поверне попередні дані.

```sql
BEGIN;

UPDATE products
SET price = price + 100
WHERE id = 1;

ROLLBACK;
```

У цьому прикладі ціна залишиться попередньою. Щоб зберегти зміну, замість `ROLLBACK` потрібно виконати `COMMIT`.

Властивості **ACID**: атомарність, узгодженість, ізольованість і довговічність. Поведінка паралельних транзакцій залежить від СУБД та рівня ізоляції.

## 20. SQLite у Python і параметризовані запити

Модуль `sqlite3` входить до стандартної бібліотеки Python.

```python
import sqlite3

connection = sqlite3.connect(":memory:")

try:
    with connection:
        connection.execute(
            "CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT NOT NULL)"
        )
        connection.execute(
            "INSERT INTO users (name) VALUES (?)",
            ("Vasyl",),
        )

    rows = connection.execute(
        "SELECT id, name FROM users WHERE name = ?",
        ("Vasyl",),
    ).fetchall()
    print(rows)  # [(1, 'Vasyl')]
finally:
    connection.close()
```

`:memory:` створює тимчасову базу в пам’яті. Для файлової бази можна передати `'learning.db'`.

Значення передаються окремо від SQL-тексту через параметри `?`. Не слід підставляти введені користувачем значення через f-рядки чи конкатенацію. Для одного параметра потрібен одноелементний кортеж `(value,)`.

`with connection:` керує підтвердженням або відкатом транзакції, але **не закриває підключення**. Для цього викликається `close()`.

## 21. Що таке SQLAlchemy

**SQLAlchemy** — бібліотека Python для роботи з реляційними базами даних. Вона має два основні рівні:

- **Core:** опис таблиць і побудова SQL-виразів через Python.
- **ORM (Object-Relational Mapping):** зіставлення класів Python із таблицями, а об’єктів — із записами.

ORM побудований поверх Core. Він допомагає працювати з об’єктами, але розуміння SQL, JOIN і транзакцій залишається потрібним. Огляд: [SQLAlchemy Unified Tutorial](https://docs.sqlalchemy.org/en/20/tutorial/).

| Компонент | Роль |
| --- | --- |
| `Engine` | Поєднує діалект і керування підключеннями |
| `Dialect` | Враховує особливості СУБД і драйвера |
| `Connection` | Представляє отримане підключення для виконання SQL |
| `MetaData` | Зберігає описи таблиць і їхніх зв’язків |
| `Table`, `Column` | Описують таблицю та її стовпці у Core |
| `Session` | Відстежує ORM-об’єкти та керує їх збереженням у транзакції |

Встановлення у віртуальному середовищі:

```bash
python -m pip install "SQLAlchemy>=2.0,<2.1"
```

Приклади нижче використовують API гілки 2.0. Для SQLite підходить стандартний драйвер `sqlite3`; для інших СУБД потрібен відповідний драйвер.

## 22. Engine та адреса підключення

```python
from sqlalchemy import create_engine

engine = create_engine("sqlite:///learning.db", echo=True)
```

`sqlite:///learning.db` означає файл відносно поточної робочої папки процесу. `sqlite:///:memory:` — база в пам’яті. `echo=True` виводить SQL для навчання й налагодження.

Загальний формат серверного підключення:

```text
dialect+driver://username:password@host:port/database
```

Наприклад, назви діалектів і драйверів можуть мати вигляд `postgresql+psycopg` або `mysql+pymysql`. Зміна СУБД може вимагати адаптації типів та специфічних запитів навіть при використанні SQLAlchemy.

## 23. SQLAlchemy Core: опис таблиці та CRUD

Приклад самодостатній: він створює окрему базу в пам’яті.

```python
from sqlalchemy import (
    Column, Integer, MetaData, String, Table,
    create_engine, delete, insert, select, update,
)

engine = create_engine("sqlite:///:memory:")
metadata = MetaData()

countries = Table(
    "countries",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("name", String(100), nullable=False),
    Column("code", String(3), nullable=False, unique=True),
)

metadata.create_all(engine)

# Create: успішний вихід із engine.begin() підтверджує транзакцію.
with engine.begin() as connection:
    connection.execute(
        insert(countries),
        [{"name": "Ukraine", "code": "UKR"},
         {"name": "Canada", "code": "CAN"}],
    )

# Read: .c дає доступ до стовпців таблиці.
with engine.connect() as connection:
    statement = select(countries.c.name).where(countries.c.code == "UKR")
    print(connection.execute(statement).scalars().all())  # ['Ukraine']

# Update.
with engine.begin() as connection:
    connection.execute(
        update(countries)
        .where(countries.c.code == "CAN")
        .values(name="Canada (updated)")
    )

# Delete.
with engine.begin() as connection:
    connection.execute(delete(countries).where(countries.c.code == "CAN"))
```

`engine.begin()` надає підключення й транзакцію: успішний вихід виконує commit, помилка — rollback. Сам `engine.connect()` не підтверджує зміни автоматично. Детальніше: [транзакції та виконання запитів](https://docs.sqlalchemy.org/en/20/tutorial/dbapi_transactions.html).

`create_all()` створює відсутні таблиці, але не оновлює структуру наявних відповідно до змін у Python-коді. Для змін схеми застосовують міграції.

## 24. SQLAlchemy ORM: моделі та зв’язки

У стилі 2.0 модель успадковується від `DeclarativeBase`. `Mapped` описує тип атрибута, а `mapped_column()` — параметри стовпця. Приклад оголошення моделей: [ORM Quick Start](https://docs.sqlalchemy.org/en/20/orm/quickstart.html).

Наступні два Python-блоки виконуються послідовно в одному файлі; вони використовують окрему базу в пам’яті.

```python
from sqlalchemy import ForeignKey, Integer, String, create_engine, select
from sqlalchemy.orm import (
    DeclarativeBase, Mapped, mapped_column, relationship, sessionmaker,
)


class Base(DeclarativeBase):
    pass


class Product(Base):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    price: Mapped[int] = mapped_column(Integer, nullable=False)

    orders: Mapped[list["Order"]] = relationship(back_populates="product")


class Order(Base):
    __tablename__ = "orders"

    id: Mapped[int] = mapped_column(primary_key=True)
    customer_name: Mapped[str] = mapped_column(String(100), nullable=False)
    product_id: Mapped[int] = mapped_column(ForeignKey("products.id"))
    amount: Mapped[int] = mapped_column(Integer, nullable=False)

    product: Mapped[Product] = relationship(back_populates="orders")


engine = create_engine("sqlite:///:memory:")
Base.metadata.create_all(engine)
SessionLocal = sessionmaker(bind=engine)
```

`ForeignKey` описує зовнішній ключ у схемі, а `relationship()` — навігацію між об’єктами Python: `order.product` і `product.orders`. `back_populates` пов’язує обидва боки цього відношення. У цьому ORM-прикладі кожне замовлення обов’язково має товар.

`nullable=False`, `unique=True`, `index=True` та `primary_key=True` задають різні властивості стовпця. Індекс може прискорювати пошук, але потребує місця й додає витрати під час зміни даних.

## 25. CRUD через ORM

```python
# Create: додаємо товар і пов’язане замовлення.
with SessionLocal.begin() as session:
    product = Product(name="Toaster", price=1200)
    order = Order(customer_name="ElectronicMarket", amount=2, product=product)
    session.add_all([product, order])
    session.flush()
    product_id = product.id
    order_id = order.id

# Read: пошук за первинним ключем і вибірка з умовою.
with SessionLocal() as session:
    product = session.get(Product, product_id)
    if product is not None:
        print(product.name, product.price)

    statement = select(Product).where(Product.price >= 1000)
    for product in session.scalars(statement.order_by(Product.name)):
        print(product.name)

    # JOIN: отримуємо дані замовлення разом із назвою товару.
    statement = (
        select(Order.customer_name, Product.name, Order.amount)
        .join(Order.product)
        .order_by(Order.customer_name)
    )
    for customer_name, product_name, amount in session.execute(statement):
        print(customer_name, product_name, amount)

# Update: змінюємо атрибут об’єкта в транзакції.
with SessionLocal.begin() as session:
    product = session.get(Product, product_id)
    if product is not None:
        product.price = 1300

# Delete: видаляємо замовлення.
with SessionLocal.begin() as session:
    order = session.get(Order, order_id)
    if order is not None:
        session.delete(order)
```

`session.get()` повертає об’єкт або `None`. `session.scalars(select(Product))` повертає самі об’єкти моделей; `session.execute(select(Product))` повертає рядки результату, що містять ці об’єкти. Деталі: [операції з ORM-об’єктами](https://docs.sqlalchemy.org/en/20/tutorial/orm_data_manipulation.html).

У JOIN вираз `.join(Order.product)` використовує описаний у моделі зв’язок. Тут вибираються окремі стовпці, тому `session.execute()` повертає рядки з ім’ям покупця, назвою товару й кількістю.

## 26. Session, flush, commit і rollback

| Дія | Результат |
| --- | --- |
| `session.add(obj)` | Додає новий об’єкт до сесії для подальшого збереження |
| `session.flush()` | Надсилає накопичені зміни до БД у поточній транзакції |
| `session.commit()` | Виконує flush і підтверджує транзакцію |
| `session.rollback()` | Відкочує поточну транзакцію |
| `session.close()` | Звільняє ресурси сесії; не замінює commit |

**`flush()` не підтверджує транзакцію.** Він потрібен, наприклад, щоб отримати згенерований ID до commit. Перед частиною запитів сесія може виконувати flush автоматично.

`with SessionLocal() as session:` закриває сесію, але для запису потрібен явний `commit()` або транзакційний блок. `with SessionLocal.begin() as session:` також автоматично підтверджує успішну транзакцію або відкочує її при помилці.

Після помилки flush потрібно виконати rollback перед повторним використанням тієї самої сесії. Для конкурентних задач створюють окремі сесії. Детальніше: [Session Basics](https://docs.sqlalchemy.org/en/20/orm/session_basics.html).

## 27. Типові помилки

- Плутати `INSERT` зі створенням таблиці через `CREATE TABLE`.
- Використовувати `= NULL` замість `IS NULL`.
- Виконувати `UPDATE` або `DELETE` без потрібного `WHERE`.
- Очікувати стабільного порядку результатів без `ORDER BY`.
- Плутати фільтрацію рядків через `WHERE` із фільтрацією груп через `HAVING`.
- Вибирати випадкове неагреговане поле замість обчислення `SUM(...)` для групи.
- Підставляти введення користувача безпосередньо в SQL-текст. SQLAlchemy теж потребує коректного використання параметрів, якщо запит написаний вручну.
- Забувати підтвердити транзакцію або вважати `flush()` остаточним збереженням.
- Очікувати зміни наявної таблиці після редагування моделі та виклику `create_all()`.
- Змішувати стилі API: у прикладах 2.0 використовуються `select(table)` і `select(Model)`, а не старий запис `select([table])`.
- Вважати, що `relationship()` замінює зовнішній ключ або автоматично визначає всі правила видалення пов’язаних записів.

## 28. Питання для самоперевірки

1. Чим база даних відрізняється від СУБД, а SQL — від SQLite?
2. Для чого потрібні первинний і зовнішній ключі?
3. Які SQL-команди відповідають CRUD?
4. Чому `NULL` перевіряють через `IS NULL`?
5. Чим відрізняються `WHERE` і `HAVING`?
6. Що повертають `COUNT(*)` і `COUNT(column)`, якщо в стовпці є `NULL`?
7. Коли потрібні `INNER JOIN` і `LEFT JOIN`?
8. Чим `UNION ALL` відрізняється від `UNION`?
9. Що станеться після `DELETE` без `WHERE`?
10. Для чого потрібна транзакція й коли її можна відкотити?
11. Чим SQLAlchemy Core відрізняється від ORM?
12. Які ролі мають `Engine`, `MetaData` та `Session`?
13. Чим `ForeignKey` відрізняється від `relationship()`?
14. Чому `flush()` не замінює `commit()`?
15. Чому для зміни структури наявної бази потрібні міграції?

## 29. Відео до теми

- [Відео 1](https://www.youtube.com/watch?v=ZVdIJPl_HT0).
- [Відео 2](https://www.youtube.com/watch?v=mxT20F24u-Y&list=PLTutsL3R1Uxmgu5--ihD6YS3WZk1EKRyP&index=2).
