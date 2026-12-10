time = 3725
hour = time // 3600
minutes = (time % 3600) // 60
sec = time % 60

print(f"{hour} hour {minutes} minutes {sec} seconds")