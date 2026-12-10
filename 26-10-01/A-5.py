n = int(input("Number: "))
max = n
count = 1
while n > 0:
    n = int(input("Number: "))
    if n > max:
        max = n
    count += 1  
    print(f"Max: {max}      Count: {count}")