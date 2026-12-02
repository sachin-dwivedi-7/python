numbers = ["100", "5", "20", "50", "2"]

numbers.sort()
print(numbers)
numbers.sort(key=int)
print(numbers)
numbers.sort(key=int,reverse=True)
print(numbers)
print(type("100"))