# usersCount = 158
# variable = 54
# print(usersCount + variable)
# name = "John"
# city = "Astana"
# age = "25"
# work = "IT"
# print("His name is " + name + ".Town:" + city + ". Age:" + age + ". Work:" + work)
# print(f"His name is {name}. Town{city}. Age:{age}. Work:{work}")
# num1 = 15
# num2 = 30
# result = num1 * num2
# print(result)
# rgrgrgrgrgr


# List(Список)

countUsers = [85, 25, [15, [88, 79, 25], 20], 45, 12]
print(countUsers[2][1][2])
# ---------------------------------------------------
# names = ["John", "Adam"]
# names.append("Symbat")
# print(names)
# -------------------------------------------
# names = ["Alma", "Arman", "Abai", "Kali", "Sadyk", "Adam"]
# print(len(names))
# ------------------------------------------------------------
# n = input("Enter your name:")
# print("Hello, " + n)
# -------------------------------------------------------
# names = ["Alma", "Arman", "Abai", "Kali", "Sadyk", "Adam"]
# name = input("Enter your name:")
# names.append(name)
# print(names)
# --------------------------------------------------------------
# num1 = int(input("Number1:"))
# num2 = int(input("Number2:"))
# result = num1 + num2
# print(result)
# if 5 > 3:
#     print("Astana")
# login = "Astana"
# password = "Almaty"

# log = input("Enter your login:")
# passw = input("Enter your password:")
# age = int(input("Enter your age:"))
# # if log==login:
# #
# #     if passw==password:
# #
# #         if age>17:
# #             print('Welcome')
# #         else:
# #             print('Bye')
# if log == login and passw == password and age > 17:
#     print("Welcome")
# else:
#     print("Bye")
# names = ["Alma", "Asyl", "Akbar"]
# name = input("Enter your name:")
# if name == names[0] or name == names[1] or name == names[2]:
#     print("we cannot register")
# elif name != names[0] or name != names[1] or name != names[2]:
#     names.append(name)
#     print(names)


# def helloJohn():
#     n = "John"
#     print("Hello " + n)


# def helloSam():
#     n = "Sam"
#     print("Hello " + n)


# def helloTom():
#     n = "Tom"
#     print("Hello " + n)


# helloJohn()
# helloSam()
# helloTom()
# month = input("Sezon goda:")
# if month == "leto":
#     print("zharko")
# elif month == "zima":
#     print("holodno")
# else:
#     print("takogo sezona net")


# def hello(n):
#     print("Hello, " + n)


# hello("John")


# -------------------------------------
# def calc(num1, num2):
#     result = num1 + num2
#     print(result)
# calc(10, 20)
# def calc(num1, num2, symb):
#     if symb == "+":
#         result = num1 + num2
#     elif symb == "-":
#         result = num1 - num2
#     elif symb == "/":
#         result = num1 / num2
#     elif symb == "*":
#         result = num1 * num2
#     print(result)


# calc(12, 13, "*")
# def clientInfo(name, city, age):
#     print("Зовут " + name + ".")
#     print("Город " + city + ".")
#     if age == age:
#         result = 2025 - age
#         message = "Возраст " + str(result) + "."
#     print(message)


# clientInfo("Айдос", "Астана", 1990)
# muss = [15, 25, 87, 65]
# i = 0
# while i < len(muss):
#     print(muss[i])
#     i = i + 1
# users = ["Aigul", "Aidos", "Bolat", "Nazar", "Samat"]
# for user in users:
#     print("Privet " + user)
# names = ["Alan", "Asyl", "Sapar", "Bolat", "Aiman"]
# for name in names:
#     if name == "Bolat":
#         print(f"Privet {name}")


# import random


# def gameRandom():
#     x = random.randint(1, 100)
#     attempt = 7

#     for i in range(7):
#         number = int(input("Enter the number:"))
#         if x == number:
#             print("You win")
#             break
#         elif x > number:
#             attempt = attempt - 1
#             print("The number is small. Attempt: " + str(attempt))
#         elif x < number:
#             attempt = attempt - 1
#             print("The number is big. Attempt: " + str(attempt))


# gameRandom()
# def findName(x):
#     # findName = ["Bob", "Sam", "Robert", "Dan", "John"]
#     found = False
#     name = input("Enter your name:")
#     for i in x:
#         if name == i:
#             found = True
#     if found == True:
#         print("You are in the list")
#     else:
#         print("You are not in the list")


# findName(["Bob", "Sam", "Robert", "Dan", "John"])
