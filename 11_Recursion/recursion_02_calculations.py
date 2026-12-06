def factorial(n):
   if n==0:
      return 1
   
   return n*factorial(n-1)

print(factorial(5))   

def calculate_sum(n):
   if n<=0:
      return 0

   return n+calculate_sum(n-1)

print(calculate_sum(10))


