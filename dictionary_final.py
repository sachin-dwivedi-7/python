import copy
students = {
    "Rahul": {"marks": 85, "age": 20},
    "Amit": {"marks": 45, "age": 21},
    "Rohan": {"marks": 92, "age": 19},
    "Suresh": {"marks": 35, "age": 22},
    "Vikash": {"marks": 78, "age": 20}
}

new_student = copy.deepcopy(students)

new_student.update({"ankit":{"marks":60,"age" :21}})
new_student["Amit"]["marks"]+=20
new_student.pop("Suresh")

total = 0
count = 0
marks_list =[]
for name,info in new_student.items():
    print(name,info["marks"],info["age"]) 
    count+=1
    total+=info["marks"]
    marks_list.append(info["marks"])

print("total marks",total)
print("total student",count)    
print("Average",total/count)
print("max marks",max(marks_list))
print("min marks",min(marks_list))


qualified = {}
for name,info in new_student.items():
    if info["marks"]>=60:
        print(name,info["marks"])
        qualified[name]=info["marks"]

print(students)
