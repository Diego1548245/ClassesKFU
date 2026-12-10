a = float(input("Side A: "))
b = float(input("Side B: "))
c = float(input("Side C: "))

triangle = a > 0 and b > 0 and c > 0 and a + b > c and a + c > b and b + c > a

longest = 0

if not triangle :
    print("Not a triangle")

else :
    if a == b == c:
        sides = "Equilateral"
    elif a == b or b == c or a == c:
        sides = "Isosceles"
    else:
        sides = "Scalene"

    if max(a,b,c) == a :
        if abs((b**2) + (c**2) -(a**2)) < 0.001 : angled = "Rigth-angled"
        elif (b**2) + (c**2) > (a**2) : angled = "Acute"
        else : angled = "Obtuse"

    elif max(a,b,c) == b :
        if abs((a**2) + (c**2) -(b**2)) < 0.001 : angled = "Rigth-angled"
        elif (b**2) + (c**2) > (a**2) : angled = "Acute"
        else : angled = "Obtuse"

    else :
        if abs((a**2) + (b**2) -(c**2)) < 0.001 : angled = "Rigth-angled"
        elif (b**2) + (c**2) > (a**2) : angled = "Acute"
        else : angled = "Obtuse"

    print(f"By sides: {sides} | By angles: {angled}")