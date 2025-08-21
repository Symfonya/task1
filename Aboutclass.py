class User:
    def __init__(self, name, age, city):
        self.name = name
        self.age = age
        self.city = city

    def sayInfo(self):
        print(f"Menya zovut {self.name}. Mne {self.age}. I'm from {self.city}")


user1 = User("John", 25, "Astana")
user2 = User("Sam", 30, "Almaty")
user3 = User("Bob", 25, "New york")
user1.sayInfo()
user2.sayInfo()
