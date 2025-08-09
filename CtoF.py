print("\n**Program to Convert list of Celsius to Fahrenheit **\n");
cel = []
feh = []
a=int(input("Size of List: "))
print("Enter {0} Numbers : ".format(a));
for i in range(a):
    x = float(input(""));
    cel.append(x)

# using formulae
for i in cel:
    y = (9 * i / 5 + 32)
    feh.append(y)

# printing results
print("\n^^OUTPUT^^");
print(f"Celsius {cel}");
print(f"Fahrenheit {feh}");
print("\n");
