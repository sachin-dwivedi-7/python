SUM = 0
i = 1
total = 0

while i < 41:
   
    if i % 4 == 0 and i % 8 != 0:
        SUM = SUM + i
        total=total+1
        
        print(i)
    i = i + 1    
    
print("TOTAL SUM:",SUM)
print("NUMBER OF VALUE",total)