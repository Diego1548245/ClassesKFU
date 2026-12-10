import random
secret = random.randint(1,10)

while True:
    n = int(input("Guess: "))
    if n == secret:
        print("Congratulations!")
        break
    elif n < secret : print("Higher")
    elif n > secret : print("Lower")