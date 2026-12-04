numbers = [10, 20, 30, 20, 40, 10, 50, 30]
a = set(numbers)
print(a)
print(len(numbers))
print(len(a))
duplicate = len(numbers)-len(a)
print(duplicate)
print(sorted(a))