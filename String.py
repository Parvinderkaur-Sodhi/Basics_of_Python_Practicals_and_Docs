print("\n**Program to remove space from a string using continue**\n");

string = input("Enter the String : ")

print("\n^^OUTPUT^^");
for i in string:
    if i == " " :
        continue
    print(i, end="")

print("\n")
