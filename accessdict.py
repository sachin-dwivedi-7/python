product = {
    "name": "Laptop",
    "price": 45000,
    "stock": 10,
    "brand": "HP",
    "available": True
}

avail = product["available"]
total  =product["price"]*product["stock"]

print(product["name"])
print(product["price"])
print(product["brand"])
print(product["available"])
print(type(avail))

print(total)