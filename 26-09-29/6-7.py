start = int(input("Initial hour: "))
end = int(input("Departure hour: "))
card = input("Resident card (yes/no): ")

hours = (end - start) - 1
if not (0 <= start <= 23 and 0 <= end <= 23) or end < start:
    print("Invalid")

else:
    if hours == 0:
        price = 0
    elif hours <= 4:
        price = 100 * (hours)
    else:
        price = 300 + (150 * (hours - 3))

    print(f"Paid hours: {hours}    Total: {int(price)}") if card == "no" else print(f"Paid hours: {hours}    Total: {int(price/2)}")