numbers = [10, 30, 50]

numbers.append(60)
numbers.insert(1,20)
numbers.insert(3,40)
numbers.extend([70,80,90])
numbers.append([100,110])
numbers.extend("120")
numbers.append("130")

print(numbers)
print(len(numbers))