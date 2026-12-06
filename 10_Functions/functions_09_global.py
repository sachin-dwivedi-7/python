balance = 5000
def deposit(amount):
    global balance
    balance+=amount


deposit(1000)
print(balance)
deposit(2000)
print(balance)