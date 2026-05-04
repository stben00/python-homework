class City:
    def __init__(self, name, population):
        self.name = name
        self.population = population

    def info(self):
        print(self.name, self.population)


class Movie:
    def __init__(self, title, year):
        self.title = title
        self.year = year

    def show(self):
        print(self.title, self.year)


class Laptop:
    def __init__(self, brand, ram, price):
        self.brand = brand
        self.ram = ram
        self.price = price

    def info(self):
        print(self.brand, self.ram, self.price)


class Animal:
    def __init__(self, name, type):
        self.name = name
        self.type = type

    def speak(self):
        print(self.name, "makes a sound.")


class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def discount(self, percent):
        self.price = self.price - (self.price * percent / 100)


class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius


class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def increase_salary(self, amount):
        self.salary += amount


class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius

    def to_fahrenheit(self):
        return (self.celsius * 9/5) + 32


class Counter:
    def __init__(self, value):
        self.value = value

    def increase(self):
        self.value += 1

    def decrease(self):
        self.value -= 1


class User:
    def __init__(self, username, password):
        self.username = username
        self.password = password

    def check_password(self, pw):
        return pw == self.passwordclass_City:


    def __init__(self, name, population):
        self.name = name
        self.population = population

    def info(self):
        print(self.name, self.population)


class Movie:
    def __init__(self, title, year):
        self.title = title
        self.year = year

    def show(self):
        print(self.title, self.year)


class Laptop:
    def __init__(self, brand, ram, price):
        self.brand = brand
        self.ram = ram
        self.price = price

    def info(self):
        print(self.brand, self.ram, self.price)


class Animal:
    def __init__(self, name, type):
        self.name = name
        self.type = type

    def speak(self):
        print(self.name, "makes a sound.")


class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def discount(self, percent):
        self.price = self.price - (self.price * percent / 100)


class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius


class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def increase_salary(self, amount):
        self.salary += amount


class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius

    def to_fahrenheit(self):
        return (self.celsius * 9/5) + 32


class Counter:
    def __init__(self, value):
        self.value = value

    def increase(self):
        self.value += 1

    def decrease(self):
        self.value -= 1


class User:
    def __init__(self, username, password):
        self.username = username
        self.password = password

    def check_password(self, pw):
        return pw == self.password

#
class City:
    def __init__(self, name,population ):
        self.name = name
        self.population = population

    def info(self):
        print(f"Город: | {self.name} | Population: | {self.population }  ")



c1 = City("Aktobe","KZ" )

c1.info()

