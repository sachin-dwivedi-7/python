marks = [25, 45, 60, 30, 85]

result = ["Pass" if num>=33 else "Fail" for num in marks]
print(result)

grade = ["Good" if num>=50 else "Improve " for num in marks]
print(grade)

updation = [(num+5) if num<33 else (num) for num in marks ]
print(updation)