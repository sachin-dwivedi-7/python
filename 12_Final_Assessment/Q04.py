def analyse_marks(marks):
    total = sum(marks)
    average = total / len(marks)
    highest = max(marks)
    lowest = min(marks)

    passed = 0
    failed = 0

    for score in marks:
        if score >= 33:
            passed += 1
        else:
            failed += 1

    return total, average, highest, lowest, passed, failed


marks = [85, 30, 76, 92, 25, 60]
total, average, highest, lowest, passed, failed = analyse_marks(marks)

print(f"Total: {total}")
print(f"Average: {average:.2f}")
print(f"Highest: {highest}")
print(f"Lowest: {lowest}")
print(f"Passed subjects: {passed}")
print(f"Failed subjects: {failed}")