total = 0
options = [0,1,2,3]
while True:
    button = int(input("Select option: "))
    if button not in options:
        print("Unvalid option")
    else:
        if button == 1 : total += 1
        elif button == 2 : print("Total:", total)
        elif button == 3 : total = 0
        else : break