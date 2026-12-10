grade = float(input("Enter grade: "))
attendance = float(input("Enter attendance: "))
athlete = input("Are you an athlete? yes/no: ")

if athlete == "yes":
    is_athlete = True
else:
    is_athlete = False

if (grade >= 4.5 and attendance >= 80) or (is_athlete and grade >= 4.0):
    print("Eligible")
else:
    print("Not eligible")