prices = {"tea": 80, "coffee": 120, "water": 0}

item = input()

try:
   print(prices[item])

except:
   print("Item not found")