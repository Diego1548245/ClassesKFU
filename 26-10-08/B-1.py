d = int(input("Lower bound: "))
u = int(input("Upper bound: "))

for i in range(d, u - 1):
    j = i + 2
    
    i_p = True
    if i < 2:
        i_p = False
    for n in range(2, int(i ** 0.5) + 1):
        if i % n == 0:
            i_p = False
            break
            
    j_p = True
    if i_p:
        if j < 2:
            j_p = False
        for n in range(2, int(j ** 0.5) + 1):
            if j % n == 0:
                j_p = False
                break
    
    if i_p and j_p:
        print(f"({i}, {j})")