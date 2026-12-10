s = input("File path: ")

slash = s.split("/")

dots = slash[-1].split(".")

name = ".".join(dots[0:-1])
file_type = dots[-1]

print(name)
print(file_type)
print("Slash:", slash)
print("Dots:", dots)