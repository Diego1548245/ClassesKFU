a = {"python", "git", "sql"}
b = {"git", "sql", "linux"}
c = {"git", "web"}
shared_all = a & b & c
only_a = a - (b | c)
print("Shared by all:", sorted(shared_all))
print("Only in a:", sorted(only_a))