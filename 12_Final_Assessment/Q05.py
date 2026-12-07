def digit_sum(n):
    if n == 0:
        return 0
    last_digit = n % 10
    remaining_number = n // 10
    return last_digit + digit_sum(remaining_number)


def digit_count(n):
    if n < 10:
        return 1
    remaining_number = n // 10
    return 1 + digit_count(remaining_number)


num = int(input("Enter number: "))

if num < 0:
    print("Invalid input")
else:
    print("Sum of digits:", digit_sum(num))
    print("Total digits:", digit_count(num))