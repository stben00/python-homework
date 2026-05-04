# Лямбда 1
multiply = lambda x: x * 5

print(multiply(2))
print(multiply(4))
print(multiply(10))

# Лямбда 2
check = lambda x: 10 <= x <= 20

print(check(5))
print(check(15))
print(check(21))

# Лямбда 3
length = lambda s: len(s)

print(length("hello"))
print(length("python"))
print(length("Ben"))

# Список 1
numbers = [2, 3, 4, 5, 6]

product = 1

for n in numbers:
    product *= n

print(product)


# Список 2
numbers = [5, -3, 7, -2, 10]

for i in range(len(numbers)):
    if numbers[i] < 0:
        numbers[i] = 0

print(numbers)

# Список 3
numbers = [12, 5, 9, 21, 3, 18]

numbers.sort()

print(numbers[-2])