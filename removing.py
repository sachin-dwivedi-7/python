numbers = [10, 20, 30, 20, 40, 50, 60, 70, 80]

numbers.remove(20)
removed = numbers.pop(3)
print(removed)
del numbers[3:5]
numbers.pop()
print(numbers)
print(len(numbers))
numbers.clear()
numbers.extend([100,200,300])
print(numbers)