temperature = int(input("Enter temperature: "))
rain = input("Is it raining? yes/no: ")

if 20 <= temperature <= 30 and rain == "no":
    good_for_picnic = True
else:
    good_for_picnic = False

good_for_cinema = not good_for_picnic

print("good_for_picnic:", good_for_picnic)
print("good_for_cinema:", good_for_cinema)