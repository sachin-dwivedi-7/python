a = {10, 20}
b = {10, 20, 30, 40}
c = {50, 60, 70}

print(a.issubset(b))
print(b.issuperset(a))
print(a.isdisjoint(c))
print(a.isdisjoint(b))
print(b.issubset(a))