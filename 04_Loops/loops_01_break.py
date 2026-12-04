numbers = [12, 25, 38, 42, 55, 60, 75]

user = int(input("enter the number:"))

count=0
found = False

for i in numbers:
    count+=1
    if i==user:
        
        print("number found") 
        found=True 
        break
print("element checked",count)   

if found==False:
    print("element not found")