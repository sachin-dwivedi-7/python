def calculate_grade(marks):
    if marks<0 or marks>100:
        return"invalid number"
    elif marks>=90:
        return"A"
    elif marks>=75:
         return"B"
    elif marks>=60:
        return"C"
    elif marks>=40:
        return"D"
    else:
        return "Fail"


print(calculate_grade(95))    
print(calculate_grade(78))
print(calculate_grade(65))

print(calculate_grade(35))
print(calculate_grade(102))