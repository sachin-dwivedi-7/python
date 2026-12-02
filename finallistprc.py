numbers = [45, 12, 78, 12, 90, 35, 60, 45]

a=numbers.copy()
while 12 in a:
    a.remove(12)

a.sort()
print(a)

evennumber=[]

evensum=0
count=0
for num in a:
    if num%2==0:
        evennumber.append(num)
        count+=1
        evensum=evensum+num
print(evennumber)
print(evensum)
print(evensum/count)
print(numbers)
