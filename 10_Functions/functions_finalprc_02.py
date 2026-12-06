def employee(name,**kwargs):
         print(name)
         Total=0
         salary = kwargs["salary"]
         for i,item in kwargs.items():
                 print(i,item)
                 Total+=1
               
         if salary>=30000:
            print("eligible for bonus")
         else:
           print("not eligible for bonus")
         print(Total) 
employee("Rahul", age=22, salary=25000, city="Bhopal", department="IT") 
employee(name="Amit", age=24, salary=45000, city="Delhi", department="HR")     
                