product = {
    "name": "Laptop",
    "price": 45000,
    "stock": 10,
    "brand": "HP"
}

product["color"]= 'Black'
product["brand"]= 'dell'
product["price"]+=5000
product["stock"]-=3
product.update ({"warranty": 2  ,"available": True})
product.update({"price":48000,"color":"silver"})
print(product)