items = [3, 1, 3, 2, 1, 5, 2]

unique = []

for i in items:
    if i not in unique:
        unique.append(i)

print(unique)