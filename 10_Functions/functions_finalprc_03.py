def calculate_result(*args):
    count=0
    total=0
    for i in args:
        total+=i
        count+=1
    average = total/count   

    if average>=90:
        return("A")
    elif average>=75:
        return("B")     
    elif average>=60:
        return("C")    
    elif average>=40:
        return "D"    
    else:
        return("Fail")    

def student(name,grade,course="B.tech"):
    print(name,grade,course)


grade = calculate_result(85, 90, 95)
student("Rahul", grade)

grade = calculate_result(70, 80, 60, 90)
student("Amit", grade,course="BCA")


grade = calculate_result(	30, 35, 25)
student("Rohan", grade)