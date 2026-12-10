a = {"ann", "bob"}
b = {"bob", "cy"}
c = {"bob", "dan"}
only_a = a - (b | c)
only_b = b - (a | c)
only_c = c - (a | b)
exactly_one = only_a | only_b | only_c
all_three = a & b & c
print("Exactly one:", sorted(exactly_one))
print("All three:", sorted(all_three))