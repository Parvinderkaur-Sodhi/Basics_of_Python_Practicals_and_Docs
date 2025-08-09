print("**Program to traverse tuples from list**\n");
# create a list of tuples with student
# details
name = [('Sam',7058,98.45),
        ('Jack',7059,90.67),
        ('Lily',7060,78.90),
        ('Rose',7081,67.89),
        ('Jim',7084,98.01)]

print(name);

print("\n^^OUTPUT^^");
print("Tuples of the list are :")
# iterate using for loop
for x in name:
  # iterate in each tuple element
  for y in x:
      print(y)

  print()
