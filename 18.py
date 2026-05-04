# import sqlite3
#
# conn = sqlite3.connect("lab.db")
# cursor = conn.cursor()
#
# cursor.execute("""
# CREATE TABLE IF NOT EXISTS books (
#     id INTEGER PRIMARY KEY AUTOINCREMENT,
#     title TEXT NOT NULL,
#     author TEXT NOT NULL,
#     year INTEGER NOT NULL
# )
# """)
# conn.commit()
#
# books = [
#     ("История Казахстана", "Айтматов", 1999),
#     ("Аватар", "Assyl", 2021),
#     ("Всемирная История", "Аскар", 2018)
# ]
#
# cursor.executemany(
#     "INSERT INTO books (title, author, year) VALUES (?, ?, ?)",
#     books
# )
# conn.commit()
#
# print("Все книги:")
# cursor.execute("SELECT * FROM books")
# for book in cursor.fetchall():
#     print(book)
#
# print("\nКниги после 2015 года:")
# cursor.execute("SELECT * FROM books WHERE year > 2015")
# for book in cursor.fetchall():
#     print(book)
#
# cursor.execute(
#     "UPDATE books SET author = ? WHERE title = ?",
#     ("Bekzat.R", "Аватар")
# )
# conn.commit()
#
# print("\nПосле изменения автора:")
# cursor.execute("SELECT * FROM books")
# for book in cursor.fetchall():
#     print(book)
#
# cursor.execute(
#     "DELETE FROM books WHERE title = ?",
#     ("История Казахстана",)
# )
# conn.commit()
#
# print("\nПосле удаления одной книги:")
# cursor.execute("SELECT * FROM books")
# for book in cursor.fetchall():
#     print(book)
#
# conn.close()

# 1. Таблица employees
# Создать таблицу employees:
# id
# name
# department (например: IT, HR, Sales)
# salary

# Добавить минимум 5 сотрудников.

# 2
# Посчитать, сколько сотрудников в каждом отделе
# и отсортировать по названию отдела
# 3
# Посчитать среднюю зарплату в каждом отделе
# и отсортировать по зарплате (от большего к меньшему)
# 4
# Посчитать общую сумму зарплат в каждом отделе
# и отсортировать по сумме
# 5
# Найти, сколько сотрудников получают одинаковую зарплату
# и отсортировать по зарплате


import sqlite3

conn = sqlite3.connect("company.db")
cursor = conn.cursor()


def create_table():
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS employers(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        departament TEXT
        
    )
    """)
    conn.commit()
    create_table()

employees = [
    ("Ben","Beck Developer",5000),
    ("Aya","HR",4000),
    ("Assylkhan", "Front Developer",4000),
    ("Aiba","HR",3000),
    ("Danik", "Front",2000)
]
conn.commit()

#создать 2 таблицы
# 1 cities
# id
# city_name
# 2 users
# id
# name
# age
# city_id
def insert_employees():
    cursor.executemany("""
    INSERT INTO employees ( name,departament, salary) VALUES (?,?,)
    """)