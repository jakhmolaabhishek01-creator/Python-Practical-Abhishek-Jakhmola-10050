# Name: Abhishek Jakhmola | Roll No: 10050 | Unit: 1 | Question: 1.3
# Immutable Student Gradebook Analytics

def letter_grade(percentage):
    if percentage >= 90: return "A"
    elif percentage >= 75: return "B"
    elif percentage >= 60: return "C"
    elif percentage >= 40: return "D"
    return "F"

def main():
    students = []
    n = int(input("Enter number of students: "))
    if n <= 0:
        print("Number of students must be positive.")
        return

    for i in range(n):
        print(f"\\nStudent {i + 1}")
        roll = input("Roll number: ")
        name = input("Name: ")
        marks = tuple(float(input(f"Marks in subject {j + 1} (0-100): ")) for j in range(4))
        if any(mark < 0 or mark > 100 for mark in marks):
            print("Marks must be between 0 and 100. Please restart this entry.")
            return
        students.append((roll, name, marks))

    gradebook = tuple(students)  # Nested tuple: immutable outer and inner records
    results = []
    for roll, name, marks in gradebook:  # tuple unpacking
        total = sum(marks)
        percentage = total / 4
        results.append((name, total, percentage, letter_grade(percentage), marks))

    print("\\n========== STUDENT GRADEBOOK ==========")
    for name, total, percentage, grade, marks in results:
        print(f"{name:20} Total={total:6.1f}/400  Percentage={percentage:6.2f}%  Grade={grade}")

    topper = max(results, key=lambda item: item[2])
    lowest = min(results, key=lambda item: item[2])
    averages = tuple(sum(record[2][subject] for record in gradebook) / n for subject in range(4))
    passed_all = sum(all(mark >= 40 for mark in marks) for _, _, marks in gradebook)
    ranking = tuple(item[0] for item in sorted(results, key=lambda item: item[2], reverse=True))

    print("\\nClass topper:", topper[0], f"({topper[2]:.2f}%)")
    print("Lowest scorer:", lowest[0], f"({lowest[2]:.2f}%)")
    print("Subject-wise averages:", tuple(round(x, 2) for x in averages))
    print("Students passing all subjects:", passed_all)
    print("Ranked tuple of names:", ranking)

if __name__ == "__main__":
    main()
