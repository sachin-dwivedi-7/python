numbers = [12, -5, 20, -8, 35, 0, 42, -10]

positive = [num for num in numbers if num > 0]
print(positive)
negative = [num for num in numbers if num<0]
print(negative)
positiveeven = [num for num in numbers if (num>0 and num%2==0) ]
print(positiveeven)
repalcezero = [0 if num<0 else num for num in numbers]
print(repalcezero)
square = [num*num for num in numbers if num>0]
print(square)