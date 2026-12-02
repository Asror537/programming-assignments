def collatz(n):
    res = []
    while n != 1:
        if n % 2 == 0:
            n = n // 2
            res.append(n)
        elif n % 3 == 0:
            n = (n * 3) + 1
            res.append(n)
    return res

print(collatz(int(input()))) 