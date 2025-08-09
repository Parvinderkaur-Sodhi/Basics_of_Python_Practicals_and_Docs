print("\n**Program to Print elemets at odd position of the List**\n");

my_tuple = (1, 2, 3, 4, 5, 6)
new_tuple = ()
print("Original Tuple\n", my_tuple)


for i in range(0, len(my_tuple)):
    if i & 1:
        new_tuple = new_tuple + (my_tuple[i],)

print("\n^^OUTPUT^^");
print("New tuple\n", new_tuple)
print()
