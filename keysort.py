names = ["rahul", "Amit", "vikas", "Sachin", "ankit"]

names.sort()
print(names)

names.sort(key=str.lower)
print(names)
names.sort(key=str.lower,reverse=True)
print(names)