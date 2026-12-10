mt = float(input("Meters: "))

km = mt / 1000
miles = mt / 1609.344
feet = mt * 3.28084

print(f"Kilometers: {km:.3f}")
print(f"Miles: {miles:.3f}")
print(f"Feets: {feet:.3f}")