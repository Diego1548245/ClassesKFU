pin = 1234
op = 0
crit_mult = 100
crit_max = 500
balance = 1000
options = [0,1,2,3]

for i in range(1,4):
    if int(input()) != pin : print(f"Wrong pin, {3-i} tries left") if i != 3 else print("Card blocked")
    else : 
        print("Welcome")

        while True:
            button = int(input("Select option (1,2,3,0): "))
            if button not in options: print("Unvalid option")

            elif  button == 1:
                print(f"Balance: {balance}")
                op += 1

            elif button == 2:
                wd = int(input("Withdraw amount: "))

                if wd > crit_max:
                    print("Max 500 per operation")
                elif wd % crit_mult != 0:
                    print("Multiplies of 100 only")
                elif wd > balance:
                    print("Withdraw greater than current balance")
                else:
                    balance -= wd
                    print(f"Dispensed {wd}. Balance {balance}")
                    op += 1

            elif button == 3:
                dep = int(input("Deposit amount: "))
                balance += dep
                print(f"Deposited {dep}. Balance {balance}")
                op += 1
            
            else:
                print(f"Bye. Operations: {op} Final balance: {balance}")
                break