def count_even_odd(n):
    if n == 0:
        return "zero"
    elif n % 2 == 0:
        return "even"
    else:
        return "odd"
    
print(count_even_odd(5))