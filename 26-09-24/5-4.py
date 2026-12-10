year = int(input("Year: "))

leap = (year % 4 == 0) and (year % 100 != 0) or year % 400 == 0

if leap:
    print(f"{year} is a leap year")

else : print(f"{year} is not a leap year")