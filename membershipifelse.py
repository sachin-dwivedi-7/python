apps = ["Moneyview", "Navi", "KreditBee", "Branch", "Navi"]

name = input("enter the name app:")

if name in apps:
    print("App found")
    print(apps.index(name))
    print(apps.count(name))

else:
 print("app not found")