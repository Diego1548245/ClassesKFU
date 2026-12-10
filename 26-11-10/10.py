n = int(input("Length: "))
a = [int(input()) for i in range(n)]

new = [n ** 2 for n in a
       if n > 0 and n % 2 == 0]

print(new)