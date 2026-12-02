students = {
    "Rahul": 85,
    "Amit": 45,
    "Rohan": 92,
    "Suresh": 35,
    "Vikash": 78
}
count = 0
for student,mark in students.items():
    if mark>60:
     print(student,mark) 
     count+=1
    
print(count)      