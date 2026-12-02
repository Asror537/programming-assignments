def weather_report(t):
    cold = 0
    mid = 0
    hot = 0
    for i in t:
        if i <= 0:
            cold += 1
        elif i > 0 and i <= 25:
            mid += 1
        else:
            hot += 1

    return [cold, mid, hot]
temp = [-5, 10, 22, 30, 35]

print(weather_report(temp))