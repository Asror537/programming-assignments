grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

diagonal = []
second_column = []
flat =[]

for i in range(len(grid)):
    diagonal.append(grid[i][i])

for j in range(len(grid)):
    second_column.append(grid[j][1])

for i in range(len(grid)):
    for j in grid[i]:
        flat.append(j)

print(diagonal, second_column, flat)