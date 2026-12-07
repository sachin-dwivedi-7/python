n = int(input("Enter number: "))

if n <= 0:
    print("Invalid input")
else:
    temp = n
    total_digits = 0
    digit_sum = 0
    even_count = 0
    odd_count = 0
    reversed_num = 0

    while temp > 0:
        digit = temp % 10
        total_digits += 1
        digit_sum += digit

        if digit % 2 == 0:
            even_count += 1
        else:
            odd_count += 1

        reversed_num = reversed_num * 10 + digit
        temp //= 10

    print(f"Total digits: {total_digits}")
    print(f"Sum of digits: {digit_sum}")
    print(f"Even digits: {even_count}")
    print(f"Odd digits: {odd_count}")
    print(f"Reversed number: {reversed_num}")

    if reversed_num == n:
        print("Palindrome: Yes")
    else:
        print("Palindrome: No")
        