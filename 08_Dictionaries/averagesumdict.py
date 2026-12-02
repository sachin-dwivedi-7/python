students = {
    "Rahul": 85,
    "Amit": 45,
    "Rohan": 92,
    "Suresh": 35,
    "Vikash": 78
}
total = 0
count=0

for marks in  students.values():
    total+=marks
    count+=1

print("total marks",total)
print("total student",count)   
print("average marks",total/count) 