# importing Pandas library
import pandas as pd

print("\n**Program to demonstrate Use of Pandas Library**\n");
pd.read_csv(filepath_or_buffer = "Me.csv")

# makes the passed rows header
print(pd.read_csv("Me.csv", header =[0, 2]))
print()
# make the passed column as index instead of 0, 1, 2, 3....
#pd.read_csv("Me.csv", index_col ='Type')

# uses passed cols only for data frame
#pd.read_csv("Me.csv", usecols =["Type"])

# returns pandas series if there is only one column
#print(pd.read_csv("Me.csv", usecols =["Type"], squeeze = True))

# skips the passed rows in new series
print(pd.read_csv("Me.csv", skiprows = [1, 2, 3, 4]))

print()
