prices = [12000, 4500, 8000]
quantities = [2, 10, 3]

line_totals = list(map(lambda p, q: p * q, prices, quantities))

print(line_totals)
print(sum(line_totals))