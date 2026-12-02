def password_stats(password):
    letter = 0
    num = 0
    sym = 0
    for i in password:
        if i.isalpha():
            letter += 1
        elif i.isdigit():
            num += 1
        else:
            sym += 1
    return (letter, num, sym)

print(password_stats("apple1234! "))
