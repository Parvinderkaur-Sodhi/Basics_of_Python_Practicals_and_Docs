import math

print("\n**Program to find distance between given pointst**\n");

p1 = [2, 3]
p2 = [4, 6]

print("Distance between:");
print(p1, p2);
cal_distance = math.sqrt( ((p1[0]-p2[0])**2)+((p1[1]-p2[1])**2) )

print("\n^^OUTPUT^^");
print(cal_distance);
print("\n");
