class Product:
    def __init__(self, name, colour, count, price):
        self.name = name
        self.colour = colour
        self.count = count
        self.price = price

    def chooseProduct(self):
        found = False
        p = input("Choose the product: ")
        for i in products:
            if p == self.name:
                found = True
        if found == True:
            print("Takoi tovar v nalichii")
        else:
            print("Net v nalichii! Viberite tovar iz kataloga: ")
        cvet = input("Choose the colour:  ")
        for i in products:
            if cvet == self.colour:
                found = True
        if found == True:
            print("Da ect takoi cvet")
        else:
            print("Takogo cveta net")

    # kol = int(input("Ckolko shtuk vi hotite vzyat?: "))
    # summa = kol * self.price
    # return summa


product1 = Product("Pen", ["red", "green", "yellow"], 100, 200)
product2 = Product("Notebook", ["red", "green", "yellow"], 200, 500)
product3 = Product("Eraser", ["red", "green", "yellow"], 120, 150)

products = [product1, product2, product3]

Product.chooseProduct(product1)
