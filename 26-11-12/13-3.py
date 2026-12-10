records = [("Amina", 82), ("Boris", 57), ("Dina", 91)]
if not records:
    print("No records.")
else:
    best_name, best_score = records[0]
    for name, score in records:
        if score > best_score:
            best_name = name
            best_score = score
    print(best_name, best_score)