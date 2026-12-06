def student_profile(**kwargs):
    total=0

    for name,info in kwargs.items():
        print(name,info)
        
        total+=1
    print(total)    

student_profile(name="Rahul", age=20, marks=85)

student_profile(name="Amit", age=21, city="Bhopal", course="B.Tech")        