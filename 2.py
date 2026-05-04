temp = 15

if temp < 0:
    print("Мороз")
elif 0 <= temp <= 20:
    print("Прохладно")
else:
    print("Тепло")

score = 72

if 90 <= score <= 100:
    print("Отлично")
elif 70 <= score <= 89:
    print("Хорошо")
elif 50 <= score <= 69:
    print("Удовлетворительно")
else:
    print("Не сдал")



num = -3

if num > 0:
    print("Положительное")
elif num < 0:
    print("Отрицательное")
else:
    print("Ноль")

day = "Sunday"

if day == "Saturday" or day == "Sunday":
    print("Выходной")
else:
    print("Рабочий день")


age = 45

if age < 18:
    print("Ребёнок")
elif 18 <= age <= 59:
    print("Взрослый")
else:
    print("Пенсионер")