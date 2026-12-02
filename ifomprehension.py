numbers = [12, 25, 36, 47, 50, 63, 78, 91]

evennumber = [ num for num in numbers if num%2==0]
print(evennumber)
oddnumber = [num for num in numbers if num%2!=0]
print(oddnumber)
greater = [num for num in numbers if num>50]
print(greater)

divide = [num for num in numbers if num%3==0]
print(divide)