marks = [[75, 80], [60, 85,70], [95, 88]]
for row in marks:
    total=0
    count=0
    for num in row:
        total=total+num
        count=count+1
    print("total",total,"average",total/count)      