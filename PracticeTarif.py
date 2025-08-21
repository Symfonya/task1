from datetime import date

# modul


class Tarif:
    def __init__(self, id, name, srok, price, akcia):
        self.id = id
        self.name = name
        self.srok = srok
        self.price = price
        self.akcia = akcia

    def checkDate(self):
        today = date.today()
        print(today)

    def addSale(self):
        sale = int(input("Enter sale's type: "))
        resultSale = self.price - (self.price * sale) / 100
        print(int(resultSale))


tarif1 = Tarif(1, "base", 2, 5000, 10)
tarif2 = Tarif(2, "standart", 3, 10000, 20)
tarif3 = Tarif(3, "premium", 12, 50000, 30)

tarif1.checkDate()
tarif1.addSale()
# class User:
#     def __init__(self, id, name, city, mail, tarif):
#         self.id = id
#         self.name = name
#         self.city = city
#         self.mail = mail
#         self.tarif = tarif

# user1 = User(1, "John", "Astana", "nb@mail.ru", "premium")
# user2 = User(2, "Samat", "Almaty", "samat@mail.ru", "standart")
# user3 = User(3, "Alma", "Aktobe", "alma@mail.ru", "base")
# user4 = User(4, "Sam", "Karagandy", "sam@mail.ru", "premium")
# user5 = User(5, "Ann", "Shymkent", "ann@mail.ru", "base")
# user6 = User(6, "Zangar", "Taraz", "zangar@mail.ru", "premium")
# user7 = User(7, "Ademi", "Atyrau", "ademi@mail.ru", "standart")
# user8 = User(8, "Hassak", "Aktau", "hassak@mail.ru", "base")
# user9 = User(9, "Samat", "Semey", "samat@mail.ru", "premium")
# user10 = User(10, "Zabira", "Astana", "zabira@mail.ru", "standart")
