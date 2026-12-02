marks = [
    [65, 80, 75],
    [90, 45, 85],
    [55, 95, 70]
]

total = 0
count =0
count1=0

for i in range(len(marks)):


    for j in range(len(marks[i])):
        total=total+marks[i][j]
        count=count+1
        if marks[i][j]>=75:
            count1=count1+1
        marks[i][j]+=5

print("total",total)        
print("count",count)
print("average",total/count)
print("marks>=75:",count1)
print(marks)