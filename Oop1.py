print("\n**Program on Class and Object Oriented Programming**\n");
class User:
    name = ""

    def __init__(self, name):
        self.name = name

    def sayHello(self):
        print("Welcome to the Webpage, " + self.name)

str1 = input("Please Enter your name : ");

print("\n^^OUTPUT^^");
User1 = User(str1)
User1.sayHello()
print()
