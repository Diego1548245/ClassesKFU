import random

winners = []
while len(winners) < 3:
    n = random.randint(1, 10)
    if n not in winners:
        winners.append(n)

user = []
print("3 numbers from 1 to 10")
while len(user) < 3:
    num = int(input(f"Number {len(user) + 1}: "))
    if num < 1 or num > 10:
        print("Error: Number must be between 1 y 10")
    elif num in user:
        print("Error: Number on list.")
    else:
        user.append(num)

aciertos = 0
for num in user:
    if num in winners:
        aciertos += 1

print("Winner numbers:", winners)
print("Your numbers:  ", user)
print("Guesses:       ", aciertos)
