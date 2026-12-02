product = {
    "name": "Laptop",
    "price": 45000,
    "stock": 10,
    "brand": "HP",
    "color": "Black",
    "warranty": 2
}

removed = product.pop("color")
print(removed)
print(product.pop("discount",0))
last = product.popitem()
print(last)

del product["brand"]

print(product)
print(len(product))

print(product.clear())
print(product)
print(type(product))