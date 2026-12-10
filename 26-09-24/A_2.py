temp = float(input(""))
advice = ""

if temp < 0 :
    advice = "Coat"

elif 0 <= temp <= 15 :
    advice = "Jacket"

elif 16 <= temp <= 25 :
    advice = "T-shirt"

else : advice = "Stay in the shade"

print(advice)