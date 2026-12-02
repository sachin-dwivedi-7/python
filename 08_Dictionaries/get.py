employee = {
    "name": "Amit",
    "salary": 45000,
    "department": "IT",
    "experience": 3
}


print(employee.get("name"))
print(employee.get("salary"))
print(employee.get("bonus"))
print(employee.get("bonus",5000))
print(employee.get("department","hr"))

total = employee.get("salary") + employee.get("bonus", 5000)

print(total)

print(employee)
