import random

games = 0
best = 7

while True:
    games += 1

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
                if best < t:
                    best = t
                print("You've won!")
                print("Tries used:", t)
                print("Best:", best, "in", games, "games")
                break
        
            if t == 7:
                print("You lost, it was", secret)
                print("Tries used:", t)

    repeat = input("Play again? (y/n): ")

    if repeat == "n":
        print("Bye bye")
        break