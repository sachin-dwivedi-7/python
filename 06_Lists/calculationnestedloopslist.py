marks = [[75, 80], [60, 85], [95, 88]]

total=0
count=0


for row in marks:
    for num in row:
    
        total=total+num
        count=count+1


print("total:",total)   
print("count",count)
print("average",total/count)