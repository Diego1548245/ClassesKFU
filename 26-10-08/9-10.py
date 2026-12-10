import random

secret = random.randint(1,100)
t = 0

while t < 7:
    guess = int(input("Guess the number: "))

    if guess < 1 or guess > 100:
        print("Guess out of range..")
    else:
        if secret < guess:
            print("Lower")
            t += 1
        elif secret > guess:
            print("Higher")
            t += 1
        elif secret == guess:
            t += 1
            print("You've won!")
            print("Tries used:", t)
            break
    
        if t == 7:
            print("You lost, it was", secret)
            print("Tries used:", t)