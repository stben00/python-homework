hour = 5

if 0 <= hour <= 5:
    print("Ночь")
elif 6 <= hour <= 11:
    print("Утро")
elif 12 <= hour <= 17:
    print("День")
else:
    print("Вечер")

password = "qwerty123"

if len(password) >= 8 and password != "12345678":
    print("Пароль подходит")
else:
    print("Слишком простой пароль")

age = 30
salary = 3500

if 21 <= age <= 65 and salary > 4000:
    print("Кредит одобрен")
else:
    print("Отказ")



score = 78

if score >= 90:
    print("A")
elif score >= 75:
    print("B")
elif score >= 60:
    print("C")
else:
    print("Fail")



hour = 21

if 9 <= hour <= 18:
    print("Магазин открыт")
else:
    print("Магазин закрыт")

age = 16
student = True

if age < 18 or student:
    print("Скидка есть")
else:
    print("Скидки нет")



num = 45

if num > 10 and num < 50:
    print("В диапазоне")
else:
    print("Вне диапазона")

login = "admin"
password = "1234"

if login == "admin" and password == "1234":
    print("Доступ разрешён")
else:
    print("Доступ запрещён")



age = 20
citizen = True

if age >= 18 and citizen:
    print("Может голосовать")
else:
    print("Не может голосовать")