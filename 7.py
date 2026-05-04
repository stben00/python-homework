numbers = [5, 10, 15, 20, 25, 30]

total = 0
for num in numbers:
    total += num

print("Сумма:", total)



numbers = [12, 7, 25, 3, 18]

max_num = numbers[0]
min_num = numbers[0]

for num in numbers:
    if num > max_num:
        max_num = num
    if num < min_num:
        min_num = num

print("Максимум:", max_num)
print("Минимум:", min_num)


numbers = [10, -5, 7, -3, 8, -1]

result = []

for num in numbers:
    if num >= 0:
        result.append(num)

print("Без отрицательных:", result)



numbers = (1, 2, 3, 4)

for num in numbers:
    print(num)



numbers = (5, 10, 15, 20, 25)

total = 0

for num in numbers:
    total += num

print("Сумма:", total)



data = ("Ben", 20, "Warsaw")

name, age, city = data

print(name)
print(age)
print(city)



numbers = [1, 2, 2, 3, 4, 4, 5]

unique_numbers = set(numbers)

print("Без дубликатов:", unique_numbers)




a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

common = a & b

print("Общие элементы:", common)



numbers = {5, 8, 10, 12, 15}

if 10 in numbers:
    print("10 есть в множестве")
else:
    print("10 нет в множестве")




student = {
    "name": "Ben",
    "age": 20,
    "city": "Warsaw"
}

print(student["name"])



product = {
    "name": "Laptop",
    "price": 3000
}

product["quantity"] = 5

print(product)



data = {
    "a": 10,
    "b": 20,
    "c": 30
}

for key, value in data.items():
    print(key, value)