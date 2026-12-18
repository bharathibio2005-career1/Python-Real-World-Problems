# map, filter, reduce

from functools import reduce

prices = [100, 200, 300, 400]

# map: Add 10 to each price
new_prices = list(map(lambda x: x + 10, prices))

# filter: Select prices above 200
expensive = list(filter(lambda x: x > 200, new_prices))

# reduce: Calculate total
total = reduce(lambda x, y: x + y, new_prices)

print("New Prices:", new_prices)
print("Expensive Items:", expensive)
print("Total Price:", total)
