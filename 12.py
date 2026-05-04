# date = input("Enter here: ")
#
# file = open("taks1.txt", "a+")
# # file.write("Hi there ! ")
# file.write(date + "\n")
# file.close()
from opcode import opname

# file  = open("taks1.txt", "r+")
# # print(file.read())
#
#
# for line in file:
#     print(line, end = "")
#
#
# file.close()


# date = input("Enter what u want: ")
# file = open("taks1.txt", "a")
# file.write(date + " \n ")
# file.close()


with open("photo.jpg", "rb") as source:
    data = source.read()

with open("copy_photo.jpg", "wb") as target:
    target.write(data)