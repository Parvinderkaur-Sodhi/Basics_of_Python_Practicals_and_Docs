from math import sqrt

print("\n**Program to calculate the hypotenuse of Right angle triangle**\n");

print("Input lengths of shorter sides of the triangle :")
a = float(input("a : "))
b = float(input("b : "))
c = sqrt(a**2 + b**2)


print("\n^^OUTPUT^^");
print("The length of the hypotenuse is:", c )
print()
