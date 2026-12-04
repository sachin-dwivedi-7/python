numbers = {10, 20, 30, 40, 50}

numbers.add(60)
numbers.update([70,80])
before = len(numbers)
numbers.add(20)
after = len(numbers)
if before==after:
    print("Duplicate not added")

else:
    print( "Duplicate  added" )   
numbers.remove(30)
numbers.discard(100)
print(len(numbers))
print(numbers)