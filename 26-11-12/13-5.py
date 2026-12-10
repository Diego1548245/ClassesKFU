python_club = {"ann", "bob", "dan"}
design_club = {"bob", "eve"}
either = python_club | design_club
both = python_club & design_club
python_only = python_club - design_club
design_only = design_club - python_club
one_club = python_club ^ design_club
print("Either:", sorted(either))
print("Both:", sorted(both))
print("Python only:", sorted(python_only))
print("Design only:", sorted(design_only))
print("Exactly one:", sorted(one_club))