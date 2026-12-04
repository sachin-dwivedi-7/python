numbers = [1, 2, 3, 4, 5]

count = 0
evencount=0

for i in numbers:
    for j in numbers:
        count+=1
        if (i+j)%2==0: 
         print(i,j)
         evencount+=1
print("total ",count)
print("evencount",evencount)
