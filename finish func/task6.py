def apply_discount(price):
    discount = 0
    total = 0
    for i in price:
        total += i
        if i >= 100:
            discount += 20
        elif i >= 50:
            discount += 10

    return (total, discount, total-discount)

print(apply_discount([120, 60, 30]))