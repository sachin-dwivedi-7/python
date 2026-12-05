
def analyze_numbers(*args):
    total =0

    for i in args:
        total+=i

    count=len(args)

    average=total/count
    print("Total:",total)
    print("Count:",count)
    print("Average:",total/count)

analyze_numbers(10, 20, 30, 40, 50)
analyze_numbers(15, 25, 35)



        