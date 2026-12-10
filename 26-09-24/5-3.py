grade = int(input("Grade: "))

if 100 >= grade >= 90 :
    print("A")

elif 90 > grade >= 75 :
    print("B")

elif 75 > grade >= 60 :
    print("C")

elif 60 > grade >= 0 :
    print("F")

else : print("Invalid score")