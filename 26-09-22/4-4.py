bite = int(input("Bites: "))
kb = bite / 1024
mb = bite / (1024**2)
gb = bite / (1024**3)

print(f"KB: {kb:.2f} KB")
print(f"MB: {mb:.2f} MB")
print(f"GB: {gb:.2f} GB")

gb = bite / (1000**3)

print(f"GB in decimal: {gb:.2f} GB")