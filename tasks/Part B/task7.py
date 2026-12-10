nums = [j for j in range(1, 11)]
print(list(map(lambda i: i ** 3, filter(lambda x: x % 2 == 0, nums))))