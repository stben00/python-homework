#
#
# #Инкасуляция
#
#
# class BankAccount:
#     def __init__(self, owner,balance):
#             self.owner = owner
#             self.__balance = balance
#
#     def deposit (self,amount):
#         self.amount = amount
#         self.__balance += amount
#
#         print(self.__balance)
#
#     def withdraw(self,amount):
#         if self.__balance > amount:
#             print("не удалось снять ")
#         else:
#             print("удалось")
#
#     def det_balance(self):
#         return self.__balance
#
# acc = BankAccount("Ben", 1000)
# acc.deposit(1000)
# acc.withdraw(200)
#
#
#
# class BankAccount:
#     def __init__(self,owner,balance):
#         self.owner = owner
#         self.__balance = balance
#
#     def deposit(self,amount):
#         self.__balance += amount
#         self.amount = amount
#         return self.amount
#
#     def withdraw(self, amount):
#         if amount > self.__balance:
#             print( f"Не удалось снять деньги! У вас на счету| ",{self.__balance})
#         else:
#             print (f"Удалось снять деньги", "Остаток денег|", {self.__balance})
#             self.__balance -= amount
#
#     def get_balance(self):
#         print( f"Общий баланс| ", self.__balance)
#
#
# acc = BankAccount("ben", 2000)
# acc.deposit(100)
# acc.withdraw(100)
# acc.get_balance()
#
#
# class User:
#     def __init__(self,username,password):
#         self.username = username
#         self.__password = password
#
#     def check_password(self,pw):
#         if self.__password == pw:
#             return True
#         else:
#             return False
#
#
#     def change_password(self, new_password):
#         self.__password = new_password
#         return "Пароль изменена"
#
#
# c = User("Ben", 1407)
# print(c.check_password( 1407))
# print(c.change_password(1234))
# print(c.check_password( 1407))
# print(c.check_password( 1234))
#
#
#
# class Car:
#     def __init__(self, brand,speed):
#         self.brand = brand
#         self.__speed = 0
#
#     def accelerate(self,value):
#         self.__speed += value
#
#
#     def get_speed(self):
#         return self.__speed
#
# car = Car("BMW", 180)
# print(car.accelerate(20))
# print(car.get_speed())
#
#
# #Наследование
#
#
#
# class Animal:
#     def __init__(self,name):
#         self.name = name
#
#     def speak(self):
#         print("Animal makes a sound")
#
# class Dog(Animal):
#     def bark(self):
#         print("Woof")
#
# a = Animal("Wolk")
# a.speak()
#
# d = Dog("Loli")
# d.bark()
# d.bark()
#
#
# class Vehicle:
#     def __init__(self,brand):
#         self.brand = brand
#
#     def info(self):
#         print("[1] Марка автомобиля:|", self.brand)
#
# class Car(Vehicle):
#     def __init__(self,brand,year):
#         super().__init__(brand)
#         self.year = year
#
#
#     def show(self):
#         print("[2] Марка автомобиля|", self.brand)
#         print("[2]Год|", self.year)
#
#
# v = Vehicle("NEX")
# v.info()
#
#
# c = Car("Mrs", 2024)
# c.show()
#
#
#
# class  Employee:
#     def __init__(self, name,salary):
#         self.name = name
#         self.salary = salary
#
#     def show_salary (self):
#             print(f"name:", self.name)
#             print(f"salary: ",self.salary)
#
# class Manage(Employee):
#     def __init__(self,name,salary,departament):
#         super().__init__(name, salary)
#         self.departament = departament
#
#
# e = Employee("Ben",200)
# e.show_salary()
#
# m = Manage("Tim", 1000,"IT")
# m.show_salary()
# print("Departament:",m.departament)
#
class Animal:
    def __init__(self,name,age, poroda):
        self__.name