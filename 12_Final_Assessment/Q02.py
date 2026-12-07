sub1 = int(input("Subject 1 marks: "))
sub2 = int(input("Subject 2 marks: "))
sub3 = int(input("Subject 3 marks: "))
sub4 = int(input("Subject 4 marks: "))
sub5 = int(input("Subject 5 marks: "))

invalid = (
    sub1 < 0 or sub2 < 0 or sub3 < 0 or sub4 < 0 or sub5 < 0 or
    sub1 > 100 or sub2 > 100 or sub3 > 100 or sub4 > 100 or sub5 > 100
)

if invalid:
    print("Invalid marks")
else:
    total = sub1 + sub2 + sub3 + sub4 + sub5
    percent = total / 5

    failed = (
        sub1 < 33 or sub2 < 33 or sub3 < 33 or sub4 < 33 or sub5 < 33
    )

    if failed:
        print(f"Total: {total}/500")
        print(f"Percentage: {percent}%")
        print("Result: Fail")
    else:
        if percent >= 90:
            grade = "A+"
        elif percent >= 75:
            grade = "A"
        elif percent >= 60:
            grade = "B"
        elif percent >= 45:
            grade = "C"
        else:
            grade = "D"

        print(f"Total: {total}/500")
        print(f"Percentage: {percent}%")
        print("Result: Pass")
        print(f"Grade: {grade}")