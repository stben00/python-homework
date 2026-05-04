def greet(name):
    print("Hello,", name)


def square(n):
    return n * n


def is_even(n):
    return n % 2 == 0


def max_number(a, b):
    if a > b:
        return a
    else:
        return b


def sum_to_n(n):
    total = 0
    i = 1
    while i <= n:
        total += i
        i += 1
    return total


def factorial(n):
    result = 1
    i = 1
    while i <= n:
        result *= i
        i += 1
    return result


def check_age(age):
    if age >= 18:
        return "Совершеннолетний"
    else:
        return "Несовершеннолетний"


def count_letters(text):
    count = 0
    for _ in text:
        count += 1
    return count


def multiplication_table(n):
    i = 1
    while i <= 10:
        print(n, "*", i, "=", n * i)
        i += 1


def average(a, b, c):
    return (a + b + c) / 3