i=1
total=0

while i<51:
    if i % 3 == 0 and i % 5 == 0:
        print(i)
        total=total+i
    i=i+1

print(total)      