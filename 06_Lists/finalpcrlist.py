numbers = [15, 20, 32, 7, 45, 18, 50, 9]

evencount=0
oddcount= 0
evensum=0
oddsum=0

for i in range(len(numbers)):
    if numbers[i]%2==0:
        evencount+=1
   
        evensum=evensum+numbers[i]
    else:
        oddcount+=1  

        oddsum = oddsum+numbers[i]

print(evencount)
print(oddcount)
print(evensum)
print(oddsum)   
print(evensum/evencount)     

