import math

bill = float(input("Bill amount: "))
perc_tip = float(input("Tip (%): "))
ppl = int(input("Number of people: "))

tip = bill * (perc_tip / 100)
total = bill + tip
each = math.ceil(total / ppl)
change = each * ppl - total

print("== Split the Bill ===")
print(f"Tip:        {tip:.2f}")
print(f"Total:      {total:,.2f}")
print(f"Each pays:  {each}")
print(f"Change:     {change:,.2f}")
print("=====================")