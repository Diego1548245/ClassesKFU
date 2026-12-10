age = int(input("Age: "))
student =input("Are you student? yes/no: ")

discount = age < 18 or age > 65 or student == "yes"

print(f"Student: {student}      Discount: {discount}")