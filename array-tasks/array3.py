temps = [18, 22, 31, 35, 27, 12, 9]
highest = max(temps)
lowest = min(temps)
average = sum(temps) / len(temps)

print(highest, lowest, round(average, 1))
print(sorted(temps))
print(list(reversed(sorted(temps))))