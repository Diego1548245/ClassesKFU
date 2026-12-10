n = int(input("Length: "))
numbers = [int(input()) for _ in range(n)]

best_start = 0
best_length = 1
current_start = 0
current_length = 1

for i in range(1, n):
    if numbers[i] > numbers[i - 1]:
        current_length += 1
        if current_length > best_length:
            best_length = current_length
            best_start = current_start
    else:
        current_start = i
        current_length = 1

print(numbers[best_start:best_start + best_length])