gb = float(input("GB limit: "))
use = float(input("MB used per day: "))

mb = gb * 1026
limit = mb / use
left = mb % use

print(f"Limit: {int(limit)}")
print(f"MB left: {left}")