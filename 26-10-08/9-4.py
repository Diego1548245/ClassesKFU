h = int(input())

for i in range(1,h +1):
    print(i*"*")
for i in range(h+1,0,-1):
    print(i*"*")
for i in range(1,4):
    for j in range(i):
       print(j, end="")
print()

# # age = int(input("edad"))
# # months = int(input("Meses:"))

# # if age <= 0 or months <= 0 : print("Inválido")

# # else:
# # 	if age < 18:
# # 		p = 1000 * months
# # 	elif 18 <= age <= 64:
# # 		p = 1500 * months
# # 	elif 65 <= age:
# # 		p = 900 * months
	
# # 	d = p * 0.8
# # 	print(f"Total: {p:,.2f}") if months < 12 else print(f"Total: {d:,.2f}")

# a = -1

# ds = 0
# números = 0
# total = 0
# big = 0

# while True:
# 	a = int(input("Number: "))
# 	if a == 0:
# 		break
# 	elif a < 0:
# 		print("Positive only!!!!!")
# 		continue
# 	else:
# 		n = a
# 		while n > 0:
# 			ds += n % 10
# 			n //= 10

# 	if ds > big:
# 		big = ds
# 	print(ds)
# 	total += ds
# 	ds = 0
# 	números += 1

    

# # print(números, big, total)
# n = int(input("height: ")) #n=5

# for i in range(1, n + 1): # i = 5
#     for j in range(n - i):
#         print(" ", end="") 

#     for k in range(i):
#         print("*",end="")
#     print()