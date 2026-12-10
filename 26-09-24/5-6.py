n = float(input("Number: "))

status = "positive" if n > 0 else "not positive"
print(status)

abs_val = n if n >= 0 else -n
print(f"Absolute value: {abs_val}")

file_str = "1 file" if n == 1 else f"{int(n)} files"
print(file_str)
