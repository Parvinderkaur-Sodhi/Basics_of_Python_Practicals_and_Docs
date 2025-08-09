print("\n**Program to Print the Square and Cube of the given input**\n");
def square (num):
	return  (num*num)

# User defined method to find cube
def cube (num) :
	return  (num*num*num)

# Main code
# input a number
number = int (input("Enter an integer number: "))

# square and cube
print("\n^^OUTPUT^^");
print("Square of {0} is {1}".format(number, square(number)));
print("Cube of {0} is {1}\n".format(number, cube (number)));
