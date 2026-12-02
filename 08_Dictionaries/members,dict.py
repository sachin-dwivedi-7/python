students = {
    "Rahul": 85,
    "Amit": 45,
    "Rohan": 92,
    "Suresh": 35,
    "Vikash": 78
}

names = list(students.keys())
print(names)


marks = list(students.values())
print(marks)

data = list(students.items())
print(data)

name = input("enter the name of students:")


if name in students:
    print(students[name])

else:
    print("student not found")    


for student,mark in students.items():
    print(student,mark)    