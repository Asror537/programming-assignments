data = [3, 1, 3, 2, 1, 5, 2]

unique = []

for i in data:
    if i not in unique:
        unique.append(i)

print(unique)
unique.reverse()
print(unique)
unique.clear()
print(unique)