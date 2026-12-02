numbers = [12, 25, 36, 47, 50, 63, 78, 91]

count=0
oddcount1=0
total =0
oddsum=0

for i in range(len(numbers)):
     if numbers[i]%2==0:
        
          print("even numbers",numbers[i])
          count=count+1
          total=total+numbers[i]
     else:
         oddsum=oddsum+numbers[i]
         oddcount1=oddcount1+1
   
print("Count of even",count)
print("sum of even ",total)
print("count of odd",oddcount1)
print("sum of odd",oddsum)


                 