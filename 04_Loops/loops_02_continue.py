numbers = [12, -5, 25, 0, -8, 42, 55, -10, 60]
count=0
total=0
skipped=0


for i in numbers:
    if i==0 or i<0:
     skipped+=1
     continue
    print(i)
    total+=i
    count+=1

print("skipped:",skipped)
print("total:",total) 
print("positive count",count)   