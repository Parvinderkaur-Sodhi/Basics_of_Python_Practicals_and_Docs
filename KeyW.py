print("\n**Program to demonstrate the use of keyword and positional argument**\n");

def function(name="Bob", age=18):
    print("Name is", name, "age is", age)

print("\n^^OUTPUT^^");
function()
function("Sara", 20)
function(age=20)
function(name="Sam")
function(age=25, name="Jack")
print()
