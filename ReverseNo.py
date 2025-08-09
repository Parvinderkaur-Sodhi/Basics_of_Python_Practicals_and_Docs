print("\n**Program to Print Reverse of the given Input**\n");
Number = int(input("Please Enter any Number : "));
Reverse = 0
while(Number > 0):
    Reminder = Number %10
    Reverse = (Reverse *10) + Reminder
    Number = Number //10

print("\n^^OUTPUT^^");
print("Reverse of entered number is = %d" %Reverse)
print("\n");
