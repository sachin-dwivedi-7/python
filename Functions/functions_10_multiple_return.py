def analyze(numbers):
    total=0
    count=0
    for i in numbers:
     total+=i
     count+=1


    average=total/count
    maximum = max(numbers)
    minimum = min(numbers)
    return total,count,average,maximum,minimum
numbers = [15, 25, 35, 45, 55]

total,count,average,maximum,minimum = analyze(numbers)

print(total)
print(count)
print(average)
print(maximum)
print(minimum)