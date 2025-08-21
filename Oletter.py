# def justExample(x, y):
#     found = False
#     for i in x:
#         if y == x[0] or y == x[-1]:
#             found = True

#     if found == True:
#         print("Yes")
#     else:
#         print("No")


# justExample("hiyer", "h")


# def justExample(x, y):
#     found = False
#     for y in x:
#         if y == "o":
#             found = True
#     if found == True:
#         print("Yes")
#     else:
#         print("No")


# justExample("helll", "o")


# def howmuchLetter(word, letter):
#     count = 0
#     for i in word:
#         if i == letter:
#             count = count + 1
#     print(count)


# howmuchLetter("helllo", "a")


# def addList(cities, city):
#     found = False
#     for c in cities:
#         if c == city:
#             found = True

#     if found == True:
#         print("The city already in the list")
#     else:
#         cities.append(city)
#     print(cities)


# addList(["Astana", "Almaty", "Semey"], "Aktau")
# def just(massiv, number):
#     for i in massiv:
#         if i > number:
#             print(i)


# just([50, 300, 200, 800, 200], 150)


# def justExample():
#     for i in range(1, 100):
#         number = int(input("Enter the number: "))
#         if number == 100:
#             print("You entered 100")
#             break


# justExample()


def justExample():
    i = 0
    while True:
        number = int(input("Enter the number: "))
        if number == 100:
            break
        i = i + 1


justExample()
