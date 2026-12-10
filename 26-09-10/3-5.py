import os
os.system("cls")

a = 0.1 + 0.2 == 0.3
b = round(0.1 + 0.2,2) == 0.3
c = abs((0.1 + 0.2) - 0.3) < 0.0001

print("0.1 + 0.2 == 0.3 :", a)
print("0.1 + 0.2 (Rounded) == 0.3 :", b)
print("Absolute value of 0.1 + 0.2 - 0.3 < 0.0001: ", c)

#This happens because Float values are stored in the computer as infinite numbers and when we want to operate with them the machine rounds it to the closest value, that's why when we sum 0.1 with 0.2 the result is actually 0.30000000000000004