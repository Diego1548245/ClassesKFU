coins = [1, 2, 5, 10]
total = 0
while True:
    item = int(input("Select item (1-3): "))

    if item == 1:
        price = 50
        while price > total:
            money = int(input("Insert coins: "))
            if money not in coins : print("Only 1, 2, 5 or 10")
            else:
                total += money
        print(f"Dispended, change: {abs()}")