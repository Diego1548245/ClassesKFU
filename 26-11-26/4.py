stock = {"pen":5, "book":3}

item, n = input().split()
pen_stock = int(input())

stock[item] = int(n)
stock["pen"] = pen_stock
removed = stock.pop("book")

print(removed)
print(stock)