print("\n**Program to Print table from 1 to 5 **\n");
n = 5;
num = 1;

print("^^OUTPUT^^");
for i in range(1,(n+1)):
    for j in range(1, 11):
        print(i, 'x', j, '=', i*j);
    print();
