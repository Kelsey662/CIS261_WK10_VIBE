# Kelsey Holloway
# CIS261
# WK10 VIBE Coding

"""Manage student test scores and calculate grades."""

STUDENT_FILE = "student_grades.txt"


def calculate_grade(average):
    """Return the letter grade for an average score."""
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


def make_student_record(name, student_id, test1, test2, test3):
    """Create a student dictionary with its calculated average and grade."""
    average = (test1 + test2 + test3) / 3
    return {
        "name": name,
        "id": student_id,
        "test1": test1,
        "test2": test2,
        "test3": test3,
        "average": average,
        "grade": calculate_grade(average),
    }


def get_nonempty_text(prompt):
    """Prompt until the user enters nonempty text without a pipe delimiter."""
    while True:
        value = input(prompt).strip()
        if not value:
            print("This field cannot be blank. Please try again.")
        elif "|" in value:
            print("Please do not use the | character in this field.")
        else:
            return value


def get_test_score(test_number):
    """Prompt for one test score and validate that it is between 0 and 100."""
    while True:
        try:
            score = float(input(f"Enter Test {test_number} score (0-100): "))
        except ValueError:
            print("Please enter a number.")
            continue

        if 0 <= score <= 100:
            return score
        print("The score must be between 0 and 100.")


def add_student(students):
    """Prompt for a student's information and add the calculated record."""
    print("\nAdd New Student")
    name = get_nonempty_text("Enter student name: ")
    student_id = get_nonempty_text("Enter student ID: ")
    test1 = get_test_score(1)
    test2 = get_test_score(2)
    test3 = get_test_score(3)

    student = make_student_record(name, student_id, test1, test2, test3)
    students.append(student)
    print(
        f"Student record added. Average: {student['average']:.2f}, "
        f"Grade: {student['grade']}"
    )


def display_students(students):
    """Display every student record in a formatted table."""
    if not students:
        print("\nThere are no student records to display.")
        return

    name_width = max(20, max(len(student["name"]) for student in students))
    id_width = max(12, max(len(student["id"]) for student in students))
    header = (
        f"{'Name':<{name_width}}  {'Student ID':<{id_width}}  "
        f"{'Test 1':>8}  {'Test 2':>8}  {'Test 3':>8}  "
        f"{'Average':>8}  {'Grade':>5}"
    )
    print()
    print(header)
    print("-" * len(header))

    for student in students:
        print(
            f"{student['name']:<{name_width}}  "
            f"{student['id']:<{id_width}}  "
            f"{student['test1']:>8.2f}  {student['test2']:>8.2f}  "
            f"{student['test3']:>8.2f}  {student['average']:>8.2f}  "
            f"{student['grade']:>5}"
        )


def search_student(students):
    """Find and display records whose names match without regard to case."""
    if not students:
        print("\nThere are no student records to search.")
        return

    search_name = input("\nEnter the student name to search for: ").strip()
    matches = [
        student
        for student in students
        if student["name"].casefold() == search_name.casefold()
    ]

    if matches:
        print(f"Found {len(matches)} matching student record(s):")
        display_students(matches)
    else:
        print(f"No student named '{search_name}' was found.")


def display_class_statistics(students):
    """Calculate and display the highest, lowest, and class average scores."""
    if not students:
        print("\nClass statistics are unavailable because there are no records.")
        return

    highest = max(students, key=lambda student: student["average"])
    lowest = min(students, key=lambda student: student["average"])
    class_average = sum(student["average"] for student in students) / len(students)

    print("\nClass Statistics")
    print(
        f"Highest average: {highest['average']:.2f} "
        f"({highest['name']})"
    )
    print(f"Lowest average:  {lowest['average']:.2f} ({lowest['name']})")
    print(f"Class average:   {class_average:.2f}")


def load_students():
    """Load student records from the pipe-delimited data file."""
    students = []
    try:
        with open(STUDENT_FILE, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                fields = line.rstrip("\n").split("|")
                if len(fields) != 7:
                    print(
                        f"Skipping invalid record on line {line_number}: "
                        "expected 7 fields."
                    )
                    continue

                try:
                    test1, test2, test3 = map(float, fields[2:5])
                    if not all(0 <= score <= 100 for score in (test1, test2, test3)):
                        raise ValueError("scores must be between 0 and 100")
                except ValueError as error:
                    print(
                        f"Skipping invalid record on line {line_number}: {error}."
                    )
                    continue

                if not fields[0] or not fields[1]:
                    print(
                        f"Skipping invalid record on line {line_number}: "
                        "name and ID cannot be blank."
                    )
                    continue

                students.append(
                    make_student_record(
                        fields[0], fields[1], test1, test2, test3
                    )
                )
    except FileNotFoundError:
        print("No saved student file found. Starting with an empty student list.")
    except OSError as error:
        print(f"Could not load student records: {error}")
    else:
        print(f"Loaded {len(students)} student record(s) from {STUDENT_FILE}.")

    return students


def save_students(students):
    """Save all student records and report whether the save succeeded."""
    try:
        with open(STUDENT_FILE, "w", encoding="utf-8") as file:
            for student in students:
                file.write(
                    f"{student['name']}|{student['id']}|"
                    f"{student['test1']:.2f}|{student['test2']:.2f}|"
                    f"{student['test3']:.2f}|{student['average']:.2f}|"
                    f"{student['grade']}\n"
                )
    except OSError as error:
        print(f"Could not save student records: {error}")
        return False

    print(f"Saved {len(students)} student record(s) to {STUDENT_FILE}.")
    return True


def main():
    """Load existing data and run the student grade calculator menu."""
    students = load_students()

    while True:
        print("\nStudent Grade Calculator")
        print("1. Add New Student")
        print("2. Display All Students")
        print("3. Search Student by Name")
        print("4. View Class Statistics")
        print("5. Save and Exit (or press ESC)")

        choice = input("Choose an option: ").strip()
        if choice == "\x1b" or choice.casefold() == "esc" or choice == "5":
            if save_students(students):
                print("Goodbye!")
                break
        elif choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            display_class_statistics(students)
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()