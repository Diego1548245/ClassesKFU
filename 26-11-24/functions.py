empty = {}
student = {"Name": "Mía"}
other = dict(name="Leo", year=2)
pairs = [("x",10), ("y",20)]
coords = dict(pairs)
print(coords)
print(type(empty))

grades = {"Mía":84, "Leo":91}
print(grades["Leo"])
print("Mía" in grades)
print(84 in grades)
print(len(grades))

grades["Zoe"] = 77
grades["Mía"] = 90
removed = grades.pop("Leo")
print(removed)
del grades["Zoe"]
print(grades)
print(grades.pop("unknown", None))