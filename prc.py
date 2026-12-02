age = int(input("enter your age :"))
marks = int(input("enter your marks :"))

if age>=18 and marks>=80:
    print("Full Scholarship")

elif age>=18 and marks>=60:
    print("Partial scholarship")  

else:
    print("not eligible")      