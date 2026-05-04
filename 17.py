# Проект: База данных библиотеки Нужно сделать таблицу books: • id • title • author • year
# Шаг 1 Создать таблицу
# Шаг 2 Добавить 3 книги
# Шаг 3 Вывести все книги
# Шаг 4 Найти книги после 2015 года
# Шаг 5 Изменить автора одной книги Шаг
# Шаг6 Удалить одну книгу

import sqlite3

conn = sqlite3.connect("lab.db")
cursor = conn.cursor()


cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    author TEXT NOT NULL,
    year INTEGER NOT NULL
)
""")


books = [
    ("История Казахстана", "Айтматов", 1999),
    ("Аватар", "Assyl", 2021),
    ("Всемирная История", "Аскар", 2015)
]

cursor.executemany("INSERT INTO books (title, author, year) VALUES (?, ?, ?)", books)
conn.commit()


print("Все книги:")
cursor.execute("SELECT * FROM books")
for book in cursor.fetchall():
    print(book)


print("\nКниги после 2015 года:")
cursor.execute("SELECT * FROM books WHERE year > 2015")
for book in cursor.fetchall():
    print(book)


cursor.execute("UPDATE books SET author = ? WHERE title = ?", ("Bekzat.R", "Аватар"))
conn.commit()

print("\nПосле изменения автора:")
cursor.execute("SELECT * FROM books")
for book in cursor.fetchall():
    print(book)


cursor.execute("DELETE FROM books WHERE title = ?", ("Всемирная История",))
conn.commit()

print("\nПосле удаления одной книги:")
cursor.execute("SELECT * FROM books")
for book in cursor.fetchall():
    print(book)

conn.close()

import sqlite3

conn = sqlite3.connect("lab.db")
cursor = conn.cursor()


cursor.execute("""
CREATE TABLE IF NOT EXISTS orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_name TEXT NOT NULL,
    price REAL NOT NULL
)
""")
conn.commit()


orders = [
    ("Cola", 500),
    ("Chips", 700),
    ("Cola", 500),
    ("Bread", 300),
    ("Chips", 700),
    ("Cola", 500),
    ("Milk", 450)
]

cursor.executemany(
    "INSERT INTO orders (product_name, price) VALUES (?, ?)",
    orders
)
conn.commit()


print("Сколько раз встречается каждый товар:")
cursor.execute("""
SELECT product_name, COUNT(*) as count_product
FROM orders
GROUP BY product_name
ORDER BY count_product DESC
""")
for row in cursor.fetchall():
    print(row)


print("\nОбщая сумма продаж по каждому товару:")
cursor.execute("""
SELECT product_name, SUM(price) as total_sum
FROM orders
GROUP BY product_name
ORDER BY total_sum DESC
""")
for row in cursor.fetchall():
    print(row)


print("\nСредняя цена для каждого товара:")
cursor.execute("""
SELECT product_name, AVG(price) as avg_price
FROM orders
GROUP BY product_name
ORDER BY avg_price DESC
""")
for row in cursor.fetchall():
    print(row)


print("\nСколько заказов с одинаковой ценой:")
cursor.execute("""
SELECT price, COUNT(*) as count_price
FROM orders
GROUP BY price
ORDER BY price DESC
""")
for row in cursor.fetchall():
    print(row)

conn.close()

