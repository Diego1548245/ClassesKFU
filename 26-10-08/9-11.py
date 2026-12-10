import random

secret = int(input("Secret number: "))
t = 0
h = 1
l = 100
while t < 7:
    t += 1
    guess = random.randint(h,l)

    print(f"Is it {guess}? (h/l/y)")
    ans = input()

    if ans == "h":
        h = guess + 1

    elif ans == "l":
        l = guess - 1

    elif ans == "y":
        print("Easy" )
        print("Only", t"tries")
        break

    if t == 7:
        print("I lost..")