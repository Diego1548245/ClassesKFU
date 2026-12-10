visits = ["ann", "bob", "ann", "eve", "bob"]
distinct_people = set(visits)
extra_repeats = len(visits) - len(distinct_people)
print("Total visits:", len(visits))
print("Distinct people:", len(distinct_people))
print("Extra repeat visits:", extra_repeats)
print("Sorted names:", sorted(distinct_people))