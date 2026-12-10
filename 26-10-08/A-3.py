while True:
    n = int(input("Enter number (0 to quit): "))
    
    if n == 0:
        print("Bye")
        break
        
    prime = True
    
    if n < 2:
        prime = False
    else:
        for i in range(2, int(n ** 0.5) + 1):
            if n % i == 0:
                prime = False
                break

    if prime:
        print(f"{n} is prime number.")
    else:
        print(f"{n} is not prime number.")