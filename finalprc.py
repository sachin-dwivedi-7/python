marks = [
    [65, 80, 45],
    [90, 55, 75],
    [40, 85, 60]
]
totalsum=0
totalcount=0
moresixty=0

for i in range(len(marks)):
    for j in range(len(marks[i])):
                   totalsum=totalsum+marks[i][j]
                   totalcount=totalcount+1
                   if marks[i][j]>=60:
                           moresixty+=1
                   else:
                            marks[i][j]+=5
                           

print(totalsum)  
print(totalcount)  
print(moresixty) 
print(marks)             