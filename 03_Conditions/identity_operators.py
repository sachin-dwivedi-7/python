a = [10, 20, 30]
b = a
c = a.copy()

print(a==b)
print(a is b)
print(a==c)
print(a is not c)


b.append(40)

print(a)
print(b)
print(c)

print(a==c)