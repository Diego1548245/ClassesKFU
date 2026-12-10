d = {"a": 1, "b": 2}
view = d.keys()
snapshot = list(view)
d["c"] = 3
print(list(view))
print(snapshot)