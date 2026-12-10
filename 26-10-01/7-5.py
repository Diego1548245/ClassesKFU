tries = 0

while True:
    tries += 1
    age = int(input("Age: "))

    if 0 <= age <= 120:
        break
    
    else:
        if tries == 3:
            print("Giving up")
            break
        print("Try again")