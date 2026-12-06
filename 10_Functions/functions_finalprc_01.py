def analyze_numbers(*args):
    total=0
    count=0
    even=0
    odd=0
    for i in args:
        total+=i
        count+=1
        if i%2==0:
            even+=1
        else :
            odd+=1    
    average = total/count
    minimum = min(args)
    maximum = max(args)

    return total,count,even,odd,average,minimum,maximum

total,count,even,odd,average,minimum,maximum  = analyze_numbers(12, 25, 36, 47, 58, 62)
print(total)
print(count)
print(even)
print(odd)
print(average)
print(minimum)
print(maximum)










