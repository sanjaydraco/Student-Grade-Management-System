"""
Student Grade Management System
A beginner-friendly Python project.

Features:
- Accepts a student's name and marks in five subjects
- Validates marks (0 to 100)
- Calculates total and average
- Assigns a grade
- Displays pass/fail status and a result report
"""

def get_mark(subject):
    while True:
        try:
            mark = float(input(f"Enter marks for {subject} (0-100): "))
            if 0 <= mark <= 100:
                return mark
            print("Please enter a mark between 0 and 100.")
        except ValueError:
            print("Invalid input. Please enter a number.")


def calculate_grade(average):
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"


def main():
    print("=" * 45)
    print("       STUDENT GRADE MANAGEMENT SYSTEM")
    print("=" * 45)

    name = input("Enter student name: ").strip()
    while not name:
        print("Name cannot be empty.")
        name = input("Enter student name: ").strip()

    subjects = ["Python", "Mathematics", "Physics", "Chemistry", "English"]
    marks = {}

    for subject in subjects:
        marks[subject] = get_mark(subject)

    total = sum(marks.values())
    average = total / len(subjects)
    grade = calculate_grade(average)

    # A student must score at least 35 in every subject to pass.
    passed = all(mark >= 35 for mark in marks.values())
    status = "PASS" if passed else "FAIL"

    print("\n" + "=" * 45)
    print("              STUDENT RESULT")
    print("=" * 45)
    print(f"Student Name : {name}")
    print("-" * 45)

    for subject, mark in marks.items():
        print(f"{subject:<18}: {mark:>6.1f}")

    print("-" * 45)
    print(f"{'Total':<18}: {total:>6.1f} / 500")
    print(f"{'Average':<18}: {average:>6.2f}%")
    print(f"{'Grade':<18}: {grade:>6}")
    print(f"{'Result':<18}: {status:>6}")
    print("=" * 45)

    if passed:
        print("Congratulations! You passed all subjects.")
    else:
        print("You did not pass every subject. Keep practising!")


if __name__ == "__main__":
    main()
