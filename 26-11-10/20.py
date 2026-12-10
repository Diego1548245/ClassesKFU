l = int(input("Length: "))
numbers = [int(input()) for _ in range(l)]

run = [numbers[0]]
consec_run = [1]

for i in range(1,l):
    if numbers[i] == numbers[i-1]:
        consec_run[-1] += 1

    else:
        run.append(numbers[i])
        consec_run.append(1)

print(run)
print(consec_run)