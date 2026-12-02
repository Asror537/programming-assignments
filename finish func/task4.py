def grade_report(scores):
    a = 0
    b = 0
    c = 0
    f = 0
    for i in scores:      
        if i >= 90:
            a += 1 
        elif i >= 75:
            b += 1
        elif i >= 60:
            c += 1
        else:
            f += 1
    print(f"A:{a}, B:{b}, C:{c}, F:{f}")
    
grade_report([92, 78, 64, 40, 95])