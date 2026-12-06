def show_numbers(n):
    if n==0:
     return 0
    print(n)
    show_numbers(n-1)
    print(n)

show_numbers(5)    