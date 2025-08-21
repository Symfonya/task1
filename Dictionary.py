# def whatColour():
#     found = False
#     product1 = {
#         "name": "Towel",
#         "colours": ["red", "green", "blue"],
#         "size": 100,
#         "price": 5000,
#     }
#     selectColour = input("What colour do you choose?: ")
#     for i in product1["colours"]:
#         if selectColour == i:
#             found = True
#     if found == True:
#         print("Price: " + str(product1["price"]))
#         selectPrice = int(input("Your price: "))
#         if selectPrice > product1["price"]:
#             sdacha = selectPrice - product1["price"]
#             print("Take your sdacha: " + str(sdacha))
#             print("Congratulate you with your payment!")
#         elif selectPrice < product1["price"]:
#             nedostatok = product1["price"] - selectPrice
#             print("Not enough: " + str(nedostatok))
#         elif selectPrice == product1["price"]:
#             print("Congratulate you with your purchase!")
#     else:
#         print(
#             "We haven't this colour, please choose colour from the list: red, green, blue"
#         )
#         whatColour()


# whatColour()
# def cheapProduct():
#     product1 = {
#         "name": "Maccofee",
#         "size": 100,
#         "price": 5000,
#     }
#     product2 = {
#         "name": "Nestle",
#         "size": 50,
#         "price": 1500,
#         }
#     product3 = {
#             "name": "Royal Coffee",
#             "size": 150,
#             "price": 3000
#             }
#     product4 = {
#             "name": "Royal Coffee",
#             "size": 200,
#             "price": 2000
#             }
#     products=[product1,product2,product3,product4]
#     for i in products:
#         for i in product1["price"]:
#             if Пузырьковая сортировка


# ---------------------------------
# def info(pr):
#     print("My name is " + pr["name"])


# tarif1 = {
#     "name": "standart",
#     "price": 2000,
#     "data": "1 month",
# }
# tarif2 = {"name": "middle", "price": 4000, "data": "3 month"}
# tarif3 = {"name": "premium", "price": 5000, "data": "6 month"}
# user1 = {"name": "John", "age": 25, "city": "Astana", "tarif": tarif1, "showInfo": info}
# user2 = {"name": "Sam", "age": 20, "city": "Astana", "tarif": tarif3, "showInfo": info}
# user3 = {"name": "Adam", "age": 35, "city": "Astana", "tarif": tarif2, "showInfo": info}

# user1["showInfo"](user1)
