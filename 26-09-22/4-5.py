seconds = int(input("Seconds: "))

years = seconds // (365 * 24 * 3600)
days = (seconds // (3600 * 24)) % 365
hours = (seconds // 3600) % 24
minutes = (seconds % 3600) // 60
sec = (seconds % 3600) % 60

print(f"{years, days, hours, minutes, sec}")