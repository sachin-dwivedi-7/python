unit = int(input("Enter units:"))
discount = ((unit*10)*10)/100

if unit>=0:
    if unit>200:
        
         print("Final bill:",(unit*10)-discount)
          
          
    elif unit>=101  or unit>=200:
         print("Final bill:",unit*7)   


    else:
         print("Final bill:",unit*5)
else:
     print("Invalid input")
