import copy

numbers = [100, 200, [300, 400]]

new_numbers = copy.deepcopy(numbers)
new_numbers[0]=500
new_numbers[2].append(600)
print(new_numbers)
print(numbers)