prices = [100, 250, 80]
with_vat = list(map(lambda p: round(p * 1.12, 2), prices))

print(with_vat)
