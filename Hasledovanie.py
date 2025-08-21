class Animal:
    def __init__(self, name, age, breed, speed):
        self.name = name
        self.age = age
        self.breed = breed
        self.speed = speed


class Peg:
    def __init__(self, name, age, breed, speed):
        self.name = name
        self.age = age
        self.breed = breed
        self.speed = speed

    def sayInfo(self):
        print(f"Ia {self.name}. Mne {self.age}. Poroda {self.breed}")

    def speak():
        print("Zvuk")


class Dog(Animal):
    def __init__(self, name, age, breed, speed, work):
        super().__init__(name, age, breed, speed)

        self.work = work

    def aboutWork(self):
        print(f"Ia {self.name}. Moya rabota {self.work}.")

    def speak(self):
        print("Woof")


class Cow(Animal):
    def __init__(self, name, age, breed, speed, product):
        super().__init__(name, age, breed, speed)

        self.product = product

    def aboutProduct(self):
        print(f"Ia {self.name}. Ia daiu {self.product}.")

    def speak(self):
        print("MUU")

    def walk(self):
        print("Cow will come at 6 o'clock")


class Cat(Animal):
    def __init__(self, name, age, breed, speed, colour, sleeping):
        super().__init__(name, age, breed, speed)

        self.colour = colour
        self.sleeping = sleeping

    def aboutSleeping(self):
        print(f"Cat {self.sleeping}")

    def speak(self):
        print("Meow")


dog = Dog("Dog", 5, "Labrador", 10, "police")
cat = Cat("Cat", 3, "Britanskaia", 15, "Krasniy", "Too much sleep")
cow = Cow("Korova", 17, "Astaninskaia", 12, "moloko")


dog.aboutWork()
cow.aboutProduct()
cat.aboutSleeping()
dog.speak()
cow.speak()
cat.speak()
cow.walk()


# dog = Animal("Dog", 5, "Labrador", 10)
# cat.sayInfo()
# dog.sayInfo()
