def is_positive(num):
    if num > 0:
        return True
    else:
        return False

def smaller(a,b):
    return min(a,b)

def product(n):
    for i in range(1, n):
        print(i)

def grade(score):
    if score >= 60:
        return "pass"
    else:
        return "fail"

def count_even(n):
    for i in range(1, n):
        if i % 2 == 0:
            print(i)
