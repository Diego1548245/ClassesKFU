hour = int(input("Hour: "))

if hour < 0 or hour > 23 :
    print("Invalid hour")

else :
    if hour >= 22 or hour <= 5 : print("Night")
    elif 6 <= hour <= 11 : print("Morning")
    elif 12 <= hour <= 17 : print("Afternoon")
    elif 18 <= hour <= 21 : print("Evening")