python_students = ["Rahul", "Amit", "Rohan", "Rahul", "Vikash"]
java_students = ["Amit", "Suresh", "Rohan", "Ankit", "Amit"]

python = set(python_students)
java = set(java_students)
unique1= python.union(java)
print(len(unique1))
both = python.intersection(java)
print(both)
onlypythonn = python-java
print(onlypythonn)
onlyyjava = java- python
print(onlyyjava)
onlyone = java^python
print(onlyone)

python.add("Mohit")
print(python)

java.remove("Suresh")
print(java)


print(sorted(python))
print(sorted(java))
