raw = [" Python ", "SQL", "python", "", " ", " Git"]
clean_skills = {item.strip().lower() for item in raw if item.strip()}
print(sorted(clean_skills))
print("Count:", len(clean_skills))