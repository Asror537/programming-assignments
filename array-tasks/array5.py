nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

even_nums = []
even_nums2 = [i for i in nums if i % 2 == 0]


for i in nums:
    if i % 2 == 0:
        even_nums.append(i)

print(even_nums)
print(even_nums2)