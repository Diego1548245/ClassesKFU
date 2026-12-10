deposit = float(input("Deposit per month: "))
interest = float(input("Interest % per year: "))
target = float(input("Target: "))

balance = 0
months = 0
monthy_interest = (interest / 100) / 12

while balance < target:
    balance += deposit
    balance += balance * monthy_interest
    months += 1

print(f"Months needed: {months}")
print(f"Final balance: {balance:.2f}")