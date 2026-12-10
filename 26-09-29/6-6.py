password = input("Password: ")

lenP = len(password) < 8

upper = password != password.lower()

non_letter = not password.isalpha()

if password == "" : state = "Invalid input"

elif lenP : print("Weak")

else: 
    if upper and non_letter: print("Strong")
    else : print("Medium")