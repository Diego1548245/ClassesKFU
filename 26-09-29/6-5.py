day = int(input("Day: "))
month = int(input("Month: "))
year = int(input("Year: "))

d_30 = [4, 6, 9, 11]

valid = 1 <= month <= 12 and 1 <= day <= 31
feb = month == 2
leap = (year % 4 == 0) and (year % 100 != 0) or year % 400 == 0

if not valid : print("Invalid date")

elif month in d_30 and day >= 30 : print("Invalid date")

elif feb and day <= 29 and leap : print("Valid date")

elif feb and day > 28 : print("Invalid date")

else: print("Valid date")