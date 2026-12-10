price = 0
age = int(input("Age: "))
if age < 6 :
    print("Price: Free")

else:
    day_type = input("Day (weekday / weekend): ")
    status = input("Student (yes / no): ")

    if day_type == "weekend" :
        price = 500

    elif day_type == "weekday" :
        price = 250 if status == "yes" else 350

    print(f"Price: {price}")