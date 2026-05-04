import re

# text = " 121  422 23112 oeifjoeifo  1234555 - "
# print(re.findall(r'\d+', text))




# print(re.findall(r"\b[a-zA-Z]+\b", text))

# 3
# Найти все слова длиной от 3 до 5 символов



# text = "Bekz345 benn beks344 beksat22"
# print(re.findall(r"\b[a-zA-Z]{3,5}+\b", text))


# Найти все последовательности из 2 и более цифр


# text = "warsaw2323 bish3434 32432"
# print(re.findall(r"\d{2,}+", text))


#Найти все слова, которые:
# начинаются с большой буквы
#дальше только маленькие


# text = "Ben BNen Ben32 Ben23 0909"
# print(re.findall(r"\b[A-Z][a-z]*\b", text))

#6
#Найти все email в тексте
# x = "bekzatruslanuulu@gmail.com,ben@gmai.com, hgvhsohbpi,a@b"
# print(re.findall(r"\w+@\w+\.\w+",x))
# print(re.findall(r"\b[\w.-]+@[\w.-]+\.\w+\b"))
print(re.findall(r"\b[a-zA-Z0-9._]+@[a-zA-Z0-9._]"))




# Найти все слова, которые:
# состоят из букв и циф
#длиной от 4 символов

# text = "warsaw2323 bish3434 32432 ben@gmail.com"
# print(re.findall(r'\b(?=\w*[A-Za-z])(?=\w*\d)[A-Za-z0-9]{4,}\b', text))
