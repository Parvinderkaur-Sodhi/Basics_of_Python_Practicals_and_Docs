print("\n**Program to calculate frequency of letters in a given word**\n");
def histogram(string):
    print("Given string is: ", string)
    result = {}
    for i in string :
        if i in result.keys():
            result[i] = result[i] + 1
        else:
            result[i] = 1

    print("\n^^OUTPUT^^");
    print("Dictionary =", result)

a = input("Enter a word :");
histogram(a)
print()
