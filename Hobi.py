class User:
    def __init__(self, name, age, hobbies):
        self.name = name
        self.age = age
        self.hobbies = hobbies

    def addHobby(self):
        found = False
        u = input("Enter your hobby: ")
        for i in self.hobbies:
            if u == i:
                found = True
        if found == True:
            print("We have already been this hobby! Please, enter another hobby")
        else:
            self.hobbies.append(u)
            print(self.hobbies)


user1 = User("John", 25, ["voleyball", "karaoke"])
user2 = User("Alma", 32, ["dancing", "basketball"])

user1.addHobby()
