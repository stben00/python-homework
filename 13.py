# numbers = [10, 5, 0, 2]
#
# for n in numbers:
#     try:
#         result = 100 / n
#         print(result)
#     except ZeroDivisionError:
#         print("Делить на 0 нельзя ")
#
#
# num = [1,9,2,0,1,1]
# for n in num:
#     try:
#         result = 100 / n
#         print(result)
#     except ZeroDivisionError:
#         print("Делить на 0 нельзя ")
#
# try:
#     age = int(input("Введите возраст: "))
#
#     if age < 0:
#         raise ValueError("Возраст не может быть меньше 0")
#
#     print("Ваш возраст:", age)
#
# except ValueError as e:
#     print("Ошибка:", e)
#
#
#
# try:
#     age = int(input("Enter u age: "))
#
#     if age < 0:
#         raise ValueError("Возраст не может быть меньше !")
#
#     print("ваш возраст: ", age)
#
# except ValueError as e:
#     print("Ошибка", e)
#
# try:
#     age = int(input("Введите возраст: "))
#
#     if age < 0:
#         raise ValueError("Возраст не может быть меньше 0")
#
#     print("Ваш возраст:", age)
#
# except ValueError as e:
#     print("Ошибка:", e)
# #
#
# try:
#     file = open("data.txt", "r", encoding="utf-8")
#     print(file.read())
#     file.close()
# except FileNotFoundError:
#     print("Файл не найден")
#
#
# try:
#     a = float(input("Введите первое число: "))
#     b = float(input("Введите второе число: "))
#
#     result = a / b
#     print("Результат:", result)
#
# except ValueError:
#     print("Ошибка: нужно ввести число")
# except ZeroDivisionError:
#     print("Ошибка: делить на 0 нельзя")