
import copy

numbers = [10, 20, [30, 40]]

a= numbers
b=a.copy()
c= copy.deepcopy(numbers)
a.append(50)
b[0]=100
b[2].append(60)
c[2].append(70)

print("numbers :",numbers)
print("a:",a)
print("b:",b)
print("c:",c)