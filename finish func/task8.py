def atm(balance, operations):
    rejected = 0
    for i in operations:
        if i >= 0:
            balance += i
        else:
            if balance >= abs(i):
                balance += i
            else:
                rejected += 1
    return (balance, rejected)
ops = list(map(int, input().split()))

print(atm(int(input()), ops))