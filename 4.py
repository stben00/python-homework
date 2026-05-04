while True:
    num = int(input("Введите число: "))
    if num == 5:
        print("Программа завершена")
        break


while True:
    password = input("Введите пароль: ")
    if password == "admin":
        print("Доступ разрешён")
        break


total = 0

while True:
    num = int(input("Введите число: "))
    if num == 0:
        break
    total += num

print("Сумма:", total)


while True:
    password = input("Введите пароль: ")
    if password == "admin":
        print("Доступ разрешён")
        break

count = 0

while True:
    word = input("Введите слово: ")
    count += 1
    if word == "ok":
        break

print("Количество попыток:", count)




while True:
    num = int(input("Введите число: "))

    if num == 1:
        print("Привет")
    elif num == 2:
        print("Пока")
    elif num == 0:
        break