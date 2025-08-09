print("\n**Program to Print the factorial of the given input**\n");
Number = int(input("Please Enter any Number: "))
Fact = 1;
Num = Number;
while(Number > 0):
    Fact = Number * Fact;
    Number -= 1;

print("\n^^OUTPUT^^");
print ("Factorial of {0} is {1}".format(Num, Fact));
print("\n");
